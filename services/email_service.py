import httpx

from config import config


async def add_to_email_list(email: str, name: str = None):
    """Добавление email в SendPulse / GetCourse"""
    if config.SENDPULSE_API_KEY:
        await add_to_sendpulse(email, name)

    if config.GETCOURSE_API_KEY:
        await add_to_getcourse(email, name)


async def add_to_sendpulse(email: str, name: str = None):
    """Добавление в SendPulse"""
    if not config.SENDPULSE_LIST_ID:
        return False

    url = f"https://api.sendpulse.com/addressbooks/{config.SENDPULSE_LIST_ID}/emails"
    headers = {
        "Authorization": f"Bearer {config.SENDPULSE_API_KEY}",
        "Content-Type": "application/json",
    }
    data = {
        "emails": [
            {
                "email": email,
                "variables": {
                    "name": name or "",
                    "source": "telegram_bot",
                    "status": "new",
                },
            }
        ]
    }

    async with httpx.AsyncClient(timeout=10.0) as client:
        response = await client.post(url, json=data, headers=headers)
        return response.status_code == 200


async def add_to_getcourse(email: str, name: str = None):
    """Добавление в GetCourse"""
    if not config.GETCOURSE_ACCOUNT_ID:
        return False

    url = f"https://{config.GETCOURSE_ACCOUNT_ID}.getcourse.ru/api/contacts"
    params = {
        "key": config.GETCOURSE_API_KEY,
        "email": email,
        "name": name or "",
        "tags[]": ["vpn_lead", "telegram_bot"],
    }

    async with httpx.AsyncClient(timeout=10.0) as client:
        response = await client.post(url, params=params)
        return response.status_code == 200


async def send_payment_success_email(email: str, tariff: str):
    """Отправка письма после успешной оплаты."""
    # Точка расширения: можно подключить SMTP, SendPulse transactional API и т.д.
    # Сейчас заглушка, чтобы webhook обрабатывался безопасно.
    return bool(email and tariff)
