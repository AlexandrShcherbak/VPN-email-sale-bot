from fastapi import FastAPI, Request, HTTPException
import hmac
import hashlib
from database import update_user_paid
from services.email_service import send_payment_success_email

app = FastAPI()

@app.post("/webhook/yookassa")
async def yookassa_webhook(request: Request):
    """Webhook для ЮKassa"""
    body = await request.body()
    signature = request.headers.get("X-Signature")
    
    # Проверка подписи (важно для безопасности)
    # Здесь логика проверки
    
    data = await request.json()
    
    if data.get("event") == "payment.succeeded":
        payment_data = data.get("object", {})
        metadata = payment_data.get("metadata", {})
        telegram_id = metadata.get("telegram_id")
        tariff = metadata.get("tariff")
        
        if telegram_id and tariff:
            update_user_paid(int(telegram_id), tariff)
            await send_payment_success_email(metadata.get("email"), tariff)
    
    return {"status": "ok"}

@app.post("/webhook/stripe")
async def stripe_webhook(request: Request):
    """Webhook для Stripe"""
    body = await request.body()
    signature = request.headers.get("Stripe-Signature")
    
    # Проверка подписи
    # ...
    
    return {"status": "ok"}