import httpx
from config import config

async def add_to_email_list(email: str, name: str = None):
    """Добавление email в SendPulse / GetCourse"""
    
    # Пример для SendPulse
    if config.SENDPULSE_API_KEY:
        await add_to_sendpulse(email, name)
    
    # Пример для GetCourse
    if config.GETCOURSE_API_KEY:
        await add_to_getcourse(email, name)

async def add_to_sendpulse(email: str, name: str = None):
    """Добавление в SendPulse"""
    url = "https://api.sendpulse.com/addressbooks/{}/emails".format(config.SENDPULSE_LIST_ID)
    headers = {
        "Authorization": f"Bearer {config.SENDPULSE_API_KEY}",
        "Content-Type": "application/json"
    }
    data = {
        "emails": [
            {
                "email": email,
                "variables": {
                    "name": name or "",
                    "source": "telegram_bot",
                    "status": "new"
                }
            }
        ]
    }
    
    async with httpx.AsyncClient() as client:
        response = await client.post(url, json=data, headers=headers)
        return response.status_code == 200

async def add_to_getcourse(email: str, name: str = None):
    """Добавление в GetCourse"""
    url = "https://{account}.getcourse.ru/api/contacts".format(account=config.GETCOURSE_ACCOUNT_ID)
    params = {
        "key": config.GETCOURSE_API_KEY,
        "email": email,
        "name": name or "",
        "tags[]": ["vpn_lead", "telegram_bot"]
    }
    
    async with httpx.AsyncClient() as client:
        response = await client.post(url, params=params)
        return response.status_code == 200