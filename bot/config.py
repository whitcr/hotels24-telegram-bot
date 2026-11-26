"""Runtime configuration loaded from the environment (.env supported)."""
from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


def _required(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Missing required environment variable: {name}")
    return value


@dataclass(frozen=True)
class Config:
    bot_token: str
    # Base URL of the mobile site exposing the botCabinet API (no trailing slash).
    site_base_url: str
    # Shared secret; must equal params.botApi.key configured on the site.
    bot_api_key: str
    request_timeout: float
    # Optional Redis for FSM sessions (login token, language, in-progress flows).
    # Empty => in-process MemoryStorage (lost on restart; single instance only).
    redis_url: str
    # Optional HMAC request signing (site: BOT_API_HMAC=1 + the same BOT_API_SECRET).
    bot_api_secret: str
    # Verify the site's TLS certificate. Disable ONLY for a stage site with a self-signed cert.
    verify_ssl: bool
    log_level: str


def load_config() -> Config:
    return Config(
        bot_token=_required("BOT_TOKEN"),
        site_base_url=os.getenv("SITE_BASE_URL", "https://m.hotels24.ua").rstrip("/"),
        bot_api_key=_required("BOT_API_KEY"),
        request_timeout=float(os.getenv("REQUEST_TIMEOUT_MS", "15000")) / 1000.0,
        redis_url=os.getenv("REDIS_URL", "").strip(),
        bot_api_secret=os.getenv("BOT_API_SECRET", "").strip(),
        verify_ssl=os.getenv("SITE_VERIFY_SSL", "1").strip().lower() not in ("0", "false", "no"),
        log_level=os.getenv("LOG_LEVEL", "INFO").strip().upper() or "INFO",
    )


config = load_config()
