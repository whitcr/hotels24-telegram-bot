"""Small shared helpers."""
from __future__ import annotations

import re

from aiogram.fsm.context import FSMContext

from .i18n import DEFAULT_LANG


async def get_lang(state: FSMContext) -> str:
    data = await state.get_data()
    return data.get("lang", DEFAULT_LANG)


def normalize_phone(raw: str | None) -> str:
    cleaned = re.sub(r"[^0-9+]", "", raw or "")
    if cleaned and not cleaned.startswith("+"):
        cleaned = "+" + cleaned
    return cleaned


def valid_phone(phone: str) -> bool:
    return bool(re.fullmatch(r"\+?\d{10,15}", phone or ""))


def valid_otp(code: str) -> bool:
    return bool(re.fullmatch(r"\d{4,8}", code or ""))
