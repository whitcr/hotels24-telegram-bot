"""Preflight check for deployment: `python -m bot.check`.

Verifies, without starting the bot:
  1. BOT_TOKEN is valid (Telegram getMe);
  2. the site's botCabinet API is reachable and accepts BOT_API_KEY (+ HMAC if configured);
  3. Redis is reachable (only if REDIS_URL is set).

Exit code 0 — everything is OK, 1 — something failed (details are printed).
"""
from __future__ import annotations

import asyncio
import sys

from aiogram import Bot

from .api import ApiError, CabinetApi
from .config import config


async def _check() -> bool:
    ok = True

    bot = Bot(config.bot_token)
    try:
        me = await bot.get_me()
        print(f"[OK]   Telegram: @{me.username} (id {me.id})")
    except Exception as err:  # noqa: BLE001 - report any failure
        print(f"[FAIL] Telegram getMe: {err}")
        ok = False
    finally:
        await bot.session.close()

    api = CabinetApi()
    try:
        await api.ping()
        print(f"[OK]   Site API: {config.site_base_url}/botCabinet/ping")
    except ApiError as err:
        print(f"[FAIL] Site API {config.site_base_url}: {err.code} {err.message} (HTTP {err.http_status})")
        ok = False
    finally:
        await api.close()

    if config.redis_url:
        try:
            from redis.asyncio import Redis

            redis = Redis.from_url(config.redis_url)
            await redis.ping()
            await redis.aclose()
            print("[OK]   Redis")
        except Exception as err:  # noqa: BLE001
            print(f"[FAIL] Redis {config.redis_url}: {err}")
            ok = False
    else:
        print("[WARN] REDIS_URL is not set: sessions live in memory and are lost on restart")

    return ok


def main() -> None:
    sys.exit(0 if asyncio.run(_check()) else 1)


if __name__ == "__main__":
    main()
