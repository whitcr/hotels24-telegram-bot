"""Bot entry point (long polling)."""
from __future__ import annotations

import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.fsm.storage.base import BaseStorage
from aiogram.fsm.storage.memory import MemoryStorage

from .config import config
from .handlers import routers
from .services import api


def _make_storage() -> BaseStorage:
    """Redis when REDIS_URL is set (persistent, multi-instance); otherwise in-process memory.

    Notification subscriptions do not depend on this — they live in the CRM.
    """
    if config.redis_url:
        from aiogram.fsm.storage.redis import RedisStorage

        return RedisStorage.from_url(config.redis_url)
    logging.getLogger(__name__).warning("REDIS_URL is not set: using MemoryStorage (sessions are lost on restart)")
    return MemoryStorage()


async def main() -> None:
    logging.basicConfig(level=getattr(logging, config.log_level, logging.INFO), format="%(asctime)s %(levelname)s %(name)s: %(message)s")

    bot = Bot(config.bot_token, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    dp = Dispatcher(storage=_make_storage())
    for router in routers:
        dp.include_router(router)

    try:
        # Telegram does not deliver my_chat_member by default; resolve the update types
        # from the registered handlers so "user blocked the bot" reaches the CRM.
        await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())
    finally:
        await api.close()
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())
