# VPN Email Sale Bot

Telegram-бот для воронки продаж VPN-услуг: выдача PDF, сбор email, переход к оплате и обработка webhook.

## Быстрый старт

1. Скопируйте env:
   ```bash
   cp .env.example .env
   ```
2. Заполните переменные в `.env`.
3. Запустите контейнеры:
   ```bash
   docker compose up --build
   ```

## Локальный запуск

```bash
pip install -r requirements.txt
python bot.py
```

Webhook сервер:
```bash
uvicorn webhook_server:app --reload --port 8000
```

## Платежные системы

Поддержаны:
- SeverPay
- CryptoBot
- FreeKassa

Webhook endpoints:
- `POST /webhook/severpay`
- `POST /webhook/cryptobot`
- `POST /webhook/freekassa`
