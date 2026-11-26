"""Inline / reply keyboards."""
from __future__ import annotations

from typing import Any

from aiogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    KeyboardButton,
    ReplyKeyboardMarkup,
    ReplyKeyboardRemove,
)

from .i18n import t

# Management actions shown on a booking's detail screen. Handlers are stubs for now.
MANAGE_ACTIONS = (
    ("voucher", "btn_voucher"),
    ("invoice", "btn_invoice"),
    ("dates", "btn_change_dates"),
    ("addroom", "btn_add_room"),
    ("cancel", "btn_cancel_booking"),
    ("refund", "btn_refund"),
    ("receipt", "btn_receipt"),
)


def language_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[[
            InlineKeyboardButton(text="🇺🇦 Українська", callback_data="lang:uk"),
            InlineKeyboardButton(text="🇷🇺 Русский", callback_data="lang:ru"),
            InlineKeyboardButton(text="🇬🇧 English", callback_data="lang:en"),
        ]]
    )


def main_menu_kb(lang: str | None) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=t(lang, "btn_booking_mgmt"), callback_data="menu:booking")],
            [InlineKeyboardButton(text=t(lang, "btn_hotel_search"), callback_data="menu:search")],
            [InlineKeyboardButton(text=t(lang, "btn_notifications"), callback_data="menu:notify")],
        ]
    )


def contact_kb(lang: str | None) -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text=t(lang, "btn_share_contact"), request_contact=True)]],
        resize_keyboard=True,
        one_time_keyboard=True,
    )


def remove_kb() -> ReplyKeyboardRemove:
    return ReplyKeyboardRemove()


def bookings_kb(lang: str | None, items: list[dict[str, Any]], tab: str) -> InlineKeyboardMarkup:
    rows: list[list[InlineKeyboardButton]] = []
    # Tab switcher
    active_mark = "• " if tab == "active" else ""
    history_mark = "• " if tab == "history" else ""
    rows.append([
        InlineKeyboardButton(text=f"{active_mark}{t(lang, 'tab_active')}", callback_data="tab:active"),
        InlineKeyboardButton(text=f"{history_mark}{t(lang, 'tab_history')}", callback_data="tab:history"),
    ])
    # One button per booking
    for b in items:
        title = f"№{b['id']} · {b.get('hotel_name') or '—'}"
        rows.append([InlineKeyboardButton(text=title[:64], callback_data=f"booking:{b['id']}")])
    rows.append([InlineKeyboardButton(text=t(lang, "btn_back"), callback_data="menu:root")])
    return InlineKeyboardMarkup(inline_keyboard=rows)


def booking_detail_kb(lang: str | None, booking_id: str) -> InlineKeyboardMarkup:
    rows = [
        [InlineKeyboardButton(text=t(lang, key), callback_data=f"act:{action}:{booking_id}")]
        for action, key in MANAGE_ACTIONS
    ]
    rows.append([InlineKeyboardButton(text=t(lang, "btn_back"), callback_data="menu:booking")])
    return InlineKeyboardMarkup(inline_keyboard=rows)
