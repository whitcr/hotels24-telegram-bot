"""Phone + OTP login — triggered by "Manage booking". Phone via contact share or manual entry."""
from __future__ import annotations

from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from ..api import ApiError
from ..helpers import get_lang, normalize_phone, valid_otp, valid_phone
from ..i18n import DEFAULT_LANG, t
from ..keyboards import contact_kb, remove_kb
from ..services import api
from ..states import Login
from .bookings import show_bookings

router = Router(name="auth")


@router.callback_query(F.data == "menu:booking")
async def booking_entry(cq: CallbackQuery, state: FSMContext) -> None:
    data = await state.get_data()
    lang = data.get("lang", DEFAULT_LANG)
    await cq.answer()
    if not isinstance(cq.message, Message):
        return
    if data.get("token"):
        await show_bookings(cq.message, state, "active")
        return
    await state.set_state(Login.awaiting_phone)
    await cq.message.answer(t(lang, "login_intro"))
    await cq.message.answer(t(lang, "enter_phone_manual"), reply_markup=contact_kb(lang))


async def _start_otp(message: Message, state: FSMContext, phone: str, lang: str) -> None:
    try:
        await api.otp_send(phone)
    except ApiError as err:
        await message.answer(err.message or t(lang, "error_generic"), reply_markup=remove_kb())
        return
    await state.update_data(phone=phone)
    await state.set_state(Login.awaiting_otp)
    await message.answer(t(lang, "otp_sent", phone=phone), reply_markup=remove_kb())


@router.message(Login.awaiting_phone, F.contact)
async def got_contact(message: Message, state: FSMContext) -> None:
    lang = await get_lang(state)
    contact = message.contact
    # Trust the phone only if Telegram says it belongs to THIS user (not a forwarded card).
    if not contact or contact.user_id != message.from_user.id:
        await message.answer(t(lang, "contact_not_yours"))
        return
    phone = normalize_phone(contact.phone_number)
    await _start_otp(message, state, phone, lang)


@router.message(Login.awaiting_phone, F.text)
async def got_phone_text(message: Message, state: FSMContext) -> None:
    lang = await get_lang(state)
    phone = normalize_phone(message.text)
    if not valid_phone(phone):
        await message.answer(t(lang, "phone_invalid"))
        return
    await _start_otp(message, state, phone, lang)


@router.message(Login.awaiting_otp, F.text)
async def got_otp(message: Message, state: FSMContext) -> None:
    lang = await get_lang(state)
    data = await state.get_data()
    phone = data.get("phone", "")
    code = (message.text or "").strip()
    if not valid_otp(code):
        await message.answer(t(lang, "otp_invalid"))
        return
    try:
        res = await api.otp_check(phone, code)
    except ApiError as err:
        await message.answer(err.message or t(lang, "error_generic"))
        return
    token = res.get("token")
    if not token:
        await message.answer(t(lang, "error_generic"))
        return
    await state.update_data(token=token)
    await state.set_state(None)
    await message.answer(t(lang, "login_success"), reply_markup=remove_kb())
    await show_bookings(message, state, "active")
