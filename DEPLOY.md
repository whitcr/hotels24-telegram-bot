# Деплой Telegram-бота Hotels24 (без Docker)

Бот — один долгоживущий Python-процесс. Он сам опрашивает Telegram (long polling),
поэтому **входящие порты, домен и SSL-сертификат не нужны**.

## Что нужно на сервере

| Что | Зачем |
|---|---|
| Linux с systemd, Python **3.10+** (`python3-venv`) | запуск бота |
| Исходящий HTTPS до `api.telegram.org` | получение и отправка сообщений |
| Исходящий HTTPS до сайта (`SITE_BASE_URL`, по умолчанию `https://m.hotels24.ua`) | бот ходит только в `/botCabinet/*` на сайте, в CRM напрямую — никогда |
| Redis (локальный или внешний) — рекомендуется | хранение сессий пользователей; без него сессии теряются при рестарте |

Нагрузка минимальная: хватит 1 vCPU / 256 МБ RAM.
Запускать **ровно один экземпляр** на один `BOT_TOKEN`: Telegram не отдаёт обновления
двум процессам одновременно.

## Установка

```bash
# 1. Пользователь и код
sudo useradd --system --home /opt/hotels24-telegram-bot --shell /usr/sbin/nologin tgbot
sudo git clone <URL репозитория> /opt/hotels24-telegram-bot
cd /opt/hotels24-telegram-bot

# 2. Виртуальное окружение и зависимости
sudo python3 -m venv .venv
sudo .venv/bin/pip install -r requirements.txt

# 3. Конфиг (значения — ниже)
sudo cp .env.example .env
sudo nano .env
sudo chown -R root:tgbot /opt/hotels24-telegram-bot
sudo chmod 640 .env

# 4. Проверка конфига — должно быть [OK] по всем пунктам
sudo -u tgbot .venv/bin/python -m bot.check

# 5. Сервис
sudo cp deploy/hotels24-telegram-bot.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable --now hotels24-telegram-bot
```

## Переменные `.env`

| Переменная | Обязательна | Откуда взять |
|---|---|---|
| `BOT_TOKEN` | да | @BotFather (выдаёт владелец бота) |
| `SITE_BASE_URL` | да | `https://m.hotels24.ua` (prod) или адрес stage |
| `BOT_API_KEY` | да | случайная строка; **то же значение** в env `BOT_API_KEY` на сайте |
| `REDIS_URL` | рекомендуется | например `redis://127.0.0.1:6379/0` |
| `BOT_API_SECRET` | рекомендуется | случайная строка; на сайте то же значение в `BOT_API_SECRET` + `BOT_API_HMAC=1` |
| `SITE_VERIFY_SSL` | нет | `0` только для stage с самоподписанным сертификатом |
| `LOG_LEVEL` | нет | `INFO` по умолчанию |
| `REQUEST_TIMEOUT_MS` | нет | `15000` по умолчанию |

Сгенерировать секрет: `openssl rand -hex 32`.

## Что настроить на других сервисах

**Сайт (mobile, env php-fpm / окружения):**
- `BOT_API_KEY` — совпадает с ботом. Без него API бота отвечает `503 BOT_API_DISABLED`.
- `BOT_API_HMAC=1` и `BOT_API_SECRET` — если включаете подпись запросов.
- `BOT_API_ALLOWED_IPS=<IP сервера бота>` — желательно, если у сервера постоянный IP.
- `BOT_CRM_KEY` — секрет «сайт → CRM» для подписки на уведомления; совпадает с CRM.

**CRM (`app/configs/parameters.yml`):**
- `telegram.bot.enabled: true`
- `telegram.bot.token` — **тот же** `BOT_TOKEN`: CRM сама отправляет уведомления клиентам
  напрямую в `api.telegram.org`, поэтому серверу CRM нужен исходящий доступ туда.
- `telegram.bot.username` — username бота без `@`.
- `telegram.bot.crmKey` — совпадает с `BOT_CRM_KEY` на сайте.
- После деплоя CRM очистить кэш метаданных тикетов `app/cache/metadata`.

## Эксплуатация

```bash
sudo systemctl status hotels24-telegram-bot
sudo journalctl -u hotels24-telegram-bot -f          # логи
sudo systemctl restart hotels24-telegram-bot

# Обновление
cd /opt/hotels24-telegram-bot
sudo git pull
sudo .venv/bin/pip install -r requirements.txt
sudo -u tgbot .venv/bin/python -m bot.check
sudo systemctl restart hotels24-telegram-bot
```

## Частые ошибки (`python -m bot.check`)

| Сообщение | Причина |
|---|---|
| `Telegram getMe: Unauthorized` | неверный `BOT_TOKEN` |
| `BOT_API_DISABLED` (503) | на сайте не задан `BOT_API_KEY` |
| `BOT_UNAUTHORIZED` (401) | `BOT_API_KEY` бота и сайта не совпадают |
| `SIGNATURE_INVALID` / `STALE_REQUEST` | разные `BOT_API_SECRET` или расходятся часы серверов (нужен NTP) |
| `HTTPS_REQUIRED` (403) | `SITE_BASE_URL` начинается с `http://` |
| `IP_NOT_ALLOWED` (403) | IP сервера бота не в `BOT_API_ALLOWED_IPS` на сайте |
| `NETWORK` ... `CERTIFICATE_VERIFY_FAILED` | самоподписанный сертификат на stage → `SITE_VERIFY_SSL=0` |
| в логах `Conflict: terminated by other getUpdates request` | запущено два экземпляра бота с одним токеном |
