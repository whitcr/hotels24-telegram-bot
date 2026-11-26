"""Main menu navigation (root + hotel-search stub)."""
from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from ..helpers import get_lang
from ..i18n import t
from ..keyboards import main_menu_kb

router = Router(name="menu")


@router.callback_query(F.data == "menu:root")
async def to_root(cq: CallbackQuery, state: FSMContext) -> None:
    await state.set_state(None)
    lang = await get_lang(state)
    if isinstance(cq.message, Message):
        await cq.message.answer(t(lang, "menu_title"), reply_markup=main_menu_kb(lang))
    await cq.answer()


@router.callback_query(F.data == "menu:search")
async def hotel_search(cq: CallbackQuery, state: FSMContext) -> None:
    lang = await get_lang(state)
    await cq.answer()
    if isinstance(cq.message, Message):
        await cq.message.answer(t(lang, "search_stub"))
