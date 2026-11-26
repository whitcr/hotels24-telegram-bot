"""/start and language selection."""
from aiogram import F, Router
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from ..i18n import t
from ..keyboards import language_kb, main_menu_kb
from .subscription import resume_silently

router = Router(name="start")


@router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext) -> None:
    await state.set_state(None)  # drop any in-progress flow, keep stored data
    await message.answer(t(None, "choose_language"), reply_markup=language_kb())
    # Unblocked the bot and pressed Start again → restore notification subscriptions.
    await resume_silently(message, state)


@router.callback_query(F.data.startswith("lang:"))
async def on_language(cq: CallbackQuery, state: FSMContext) -> None:
    lang = cq.data.split(":", 1)[1]
    await state.update_data(lang=lang)
    if isinstance(cq.message, Message):
        await cq.message.edit_text(t(lang, "welcome"))
        await cq.message.answer(t(lang, "menu_title"), reply_markup=main_menu_kb(lang))
    await cq.answer()
