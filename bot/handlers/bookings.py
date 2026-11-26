"""Bookings list (active/history), detail view, and management action stubs."""
from __future__ import annotations

from typing import Any

from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from ..api import ApiError
from ..i18n import DEFAULT_LANG, status_label, t
from ..keyboards import booking_detail_kb, bookings_kb
from ..services import api

router = Router(name="bookings")


async def _fetch(state: FSMContext, tab: str) -> tuple[str, list[dict[str, Any]] | None]:
    """Loads a tab's bookings and merges them into the per-user cache. Raises ApiError."""
    data = await state.get_data()
    lang = data.get("lang", DEFAULT_LANG)
    token = data.get("token")
    if not token:
        return lang, None
    res = await api.bookings(token, tab)
    items: list[dict[str, Any]] = res.get("items", [])
    cache = dict(data.get("bookings") or {})
    for b in items:
        cache[str(b["id"])] = b
    await state.update_data(bookings=cache, tab=tab)
    return lang, items


async def _handle_api_error(message: Message, state: FSMContext, err: ApiError) -> None:
    lang = (await state.get_data()).get("lang", DEFAULT_LANG)
    if err.is_auth_error:
        await state.update_data(token=None)
        await message.answer(t(lang, "error_auth"))
    else:
        await message.answer(err.message or t(lang, "error_generic"))


def _format_detail(lang: str, b: dict[str, Any]) -> str:
    return t(
        lang,
        "booking_detail",
        hotel=b.get("hotel_name") or "—",
        address=b.get("address") or "",
        id=b.get("id"),
        status=status_label(lang, b.get("status", "")),
        frm=b.get("date_start") or "—",
        to=b.get("date_end") or "—",
        nights=b.get("nights") or 1,
        guests=b.get("guests_total") or 0,
        total=b.get("total") or 0,
        currency=b.get("currency") or "UAH",
    )


async def show_bookings(message: Message, state: FSMContext, tab: str = "active") -> None:
    """Sends a fresh bookings list message (used after login / from the menu)."""
    try:
        lang, items = await _fetch(state, tab)
    except ApiError as err:
        await _handle_api_error(message, state, err)
        return
    if items is None:
        lang = (await state.get_data()).get("lang", DEFAULT_LANG)
        await message.answer(t(lang, "error_auth"))
        return
    text = t(lang, "your_bookings") if items else t(lang, "bookings_empty")
    await message.answer(text, reply_markup=bookings_kb(lang, items, tab))


@router.callback_query(F.data.startswith("tab:"))
async def switch_tab(cq: CallbackQuery, state: FSMContext) -> None:
    tab = cq.data.split(":", 1)[1]
    await cq.answer()
    if not isinstance(cq.message, Message):
        return
    try:
        lang, items = await _fetch(state, tab)
    except ApiError as err:
        await _handle_api_error(cq.message, state, err)
        return
    if items is None:
        return
    text = t(lang, "your_bookings") if items else t(lang, "bookings_empty")
    await cq.message.edit_text(text, reply_markup=bookings_kb(lang, items, tab))


@router.callback_query(F.data.startswith("booking:"))
async def booking_detail(cq: CallbackQuery, state: FSMContext) -> None:
    booking_id = cq.data.split(":", 1)[1]
    data = await state.get_data()
    lang = data.get("lang", DEFAULT_LANG)
    booking = (data.get("bookings") or {}).get(booking_id)
    await cq.answer()
    if not isinstance(cq.message, Message):
        return
    if not booking:
        await show_bookings(cq.message, state, data.get("tab", "active"))
        return
    await cq.message.edit_text(_format_detail(lang, booking), reply_markup=booking_detail_kb(lang, booking_id))


@router.callback_query(F.data.startswith("act:"))
async def manage_action(cq: CallbackQuery, state: FSMContext) -> None:
    # act:<action>:<id> — voucher / invoice / dates / addroom / cancel / refund / receipt.
    # Stubbed for now; concrete flows land once the TZ questions are answered.
    lang = (await state.get_data()).get("lang", DEFAULT_LANG)
    await cq.answer(t(lang, "action_stub"), show_alert=True)
