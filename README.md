# Hotels24 Cabinet Bot (foundation)

Telegram bot for cabinet self-service. **Standalone** — meant to run on its own host.
It talks **only** to the mobile site's `botCabinet` API (documented in the mobile-site repo,
`site/protected/controllers/BOT_API.md`, branch `Personal-Account`); it never touches the
CRM/backend directly.

**Deployment (no Docker): see [DEPLOY.md](DEPLOY.md).**

## Status: foundation only

Implemented (the flow scaffold):
- `/start` → **language** selection (uk / ru / en)
- **Main menu**: Manage booking · Hotel search (stub)
- **Manage booking** → **phone + OTP login** (share contact *or* type the number).
  Contact is trusted only when `contact.user_id == from.id`.
- After login → **bookings list** with **Active / History** tabs, one button per booking
- Tap a booking → **detail** + **management buttons** (voucher, invoice, change dates,
  book another room, cancel, refund details, receipt)

**Booking notifications (B2B TZ «Відправка повідомлень В2В клієнтам через Telegram-бот»):**
- `/start s<token>` — personal one-time invite from the CRM («Запрошення» button, voucher,
  personal-manager message) → subscribes this chat to the invite's phone.
- `/start subscribe`, menu «🔔 Booking notifications», or a used/invalid invite → asks for the
  user's **own** contact (`contact.user_id == from.id`; typed numbers are not accepted).
- `my_chat_member` → `kicked` (user blocked the bot) → CRM status «Відписався».
- plain `/start` → restores subscriptions dropped by a block.
- The CRM then sends booking messages **directly** via the Bot API (`chat_id`), falling back
  to TurboSMS (Viber→SMS) on errors; the bot only manages the subscription.
  Endpoints: `botCabinet/subscribe|unsubscribe|resume` (see BOT_API.md).

**Not implemented yet** (deliberately): every management button is a stub
(`🚧 under development`). Those flows depend on decisions still open with the TZ author
(the "Self-Service бот" ticket/email sink, invoice source, voucher-as-link, file upload).

## Architecture

```
Telegram → this bot (aiogram) ──HTTPS──> site /botCabinet/* ──> CRM personal-account API
                          X-Bot-Api-Key (bot) + Bearer <user token>
```

- `bot/config.py`  — env (`BOT_TOKEN`, `SITE_BASE_URL`, `BOT_API_KEY`)
- `bot/api.py`     — async client for `botCabinet/*` (`ping/otpSend/otpCheck/bookings/voucher`)
- `bot/i18n.py`    — uk/ru/en strings + booking status labels
- `bot/states.py`  — login FSM
- `bot/keyboards.py` — inline/reply keyboards
- `bot/handlers/`  — start, auth, bookings, menu
- `bot/handlers/subscription.py` — notification subscription (deep links, contact, block)
- `bot/check.py`   — deployment preflight (`python -m bot.check`)
- `bot/main.py`    — long-polling entry (`allowed_updates` includes `my_chat_member`)

The per-user CRM token lives in the FSM session: Redis when `REDIS_URL` is set, otherwise
in-process MemoryStorage (lost on restart). Notification subscriptions live in the CRM.

## Run locally

```bash
python3 -m venv .venv && source .venv/bin/activate   # Python 3.10+
pip install -r requirements.txt
cp .env.example .env      # fill BOT_TOKEN, BOT_API_KEY, SITE_BASE_URL
python -m bot.check       # preflight: token, site API, Redis
python -m bot.main
```

`BOT_API_KEY` must equal the site's `BOT_API_KEY`; otherwise the API returns
`401 BOT_UNAUTHORIZED` (or `503` if unset on the site). For a local/stage site with a
self-signed certificate set `SITE_VERIFY_SSL=0`.

## Next steps

1. Get answers to the TZ questions (ticket/email sink, invoice, voucher link, uploads).
2. Add a `botCabinet/request` endpoint on the site → wire the management buttons to it.
3. Wire the voucher button to the existing `botCabinet/voucher` (returns HTML today).
4. Add rate-limit / anti-double-submit.
