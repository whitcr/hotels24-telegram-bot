"""Async client for the mobile site's botCabinet API (the only backend the bot talks to)."""
from __future__ import annotations

import hashlib
import hmac
import json
import time
from typing import Any

import httpx

from .config import config

AUTH_ERROR_CODES = {
    "PA_AUTH_REQUIRED",
    "PA_TOKEN_EXPIRED",
    "PA_BLOCKED",
    "PA_ACCESS_DENIED",
    "TOKEN_REQUIRED",
}


class ApiError(Exception):
    """Carries the site API's stable error code so handlers can branch on it."""

    def __init__(self, code: str, message: str, http_status: int = 0) -> None:
        super().__init__(message or code)
        self.code = code
        self.message = message
        self.http_status = http_status

    @property
    def is_auth_error(self) -> bool:
        return self.http_status == 401 or self.code in AUTH_ERROR_CODES


class CabinetApi:
    def __init__(self) -> None:
        self._client = httpx.AsyncClient(
            base_url=f"{config.site_base_url}/botCabinet/",
            timeout=config.request_timeout,
            headers={"X-Bot-Api-Key": config.bot_api_key},
            verify=config.verify_ssl,
        )

    async def close(self) -> None:
        await self._client.aclose()

    async def _call(self, path: str, payload: dict[str, Any], token: str | None = None) -> Any:
        # Serialize once: the HMAC signature must cover the exact bytes that are sent.
        body = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        headers = {"Content-Type": "application/json"}
        if token:
            headers["Authorization"] = f"Bearer {token}"
        if config.bot_api_secret:
            ts = str(int(time.time()))
            signed = ts.encode("ascii") + b"." + body
            headers["X-Bot-Timestamp"] = ts
            headers["X-Bot-Signature"] = hmac.new(
                config.bot_api_secret.encode("utf-8"), signed, hashlib.sha256
            ).hexdigest()
        try:
            resp = await self._client.post(path, content=body, headers=headers)
        except httpx.HTTPError as err:
            raise ApiError("NETWORK", str(err), 0) from err

        try:
            body = resp.json()
        except ValueError as err:
            raise ApiError("BAD_RESPONSE", "Invalid server response", resp.status_code) from err

        if not body.get("ok"):
            raise ApiError(
                body.get("error") or "API_ERROR",
                body.get("message") or "Request failed",
                resp.status_code,
            )
        return body.get("data")

    # --- endpoints ---------------------------------------------------------

    async def ping(self) -> dict[str, Any]:
        return await self._call("ping", {})

    async def otp_send(self, phone: str) -> dict[str, Any]:
        return await self._call("otpSend", {"phone": phone})

    async def otp_check(self, phone: str, code: str) -> dict[str, Any]:
        return await self._call("otpCheck", {"phone": phone, "code": code})

    async def bookings(self, token: str, status: str) -> dict[str, Any]:
        return await self._call("bookings", {"status": status, "limit": 50}, token=token)

    async def voucher(self, token: str, booking_number: str) -> dict[str, Any]:
        return await self._call("voucher", {"bookingNumber": booking_number}, token=token)

    # --- notification subscription (no user token; CRM keyed by phone) -------

    async def subscribe(
        self,
        chat_id: int,
        *,
        token: str | None = None,
        phone: str | None = None,
        username: str | None = None,
        first_name: str | None = None,
    ) -> dict[str, Any]:
        """Subscribe this chat by a one-time invite token OR a Telegram-verified phone.

        Returns {"result": subscribed|token_invalid|token_used|phone_invalid, "phone": masked|None}.
        """
        payload: dict[str, Any] = {"chatId": str(chat_id)}
        if token:
            payload["token"] = token
        if phone:
            payload["phone"] = phone
        if username:
            payload["username"] = username
        if first_name:
            payload["firstName"] = first_name
        return await self._call("subscribe", payload)

    async def unsubscribe(self, chat_id: int) -> dict[str, Any]:
        return await self._call("unsubscribe", {"chatId": str(chat_id)})

    async def resume(self, chat_id: int) -> dict[str, Any]:
        return await self._call("resume", {"chatId": str(chat_id)})
