import hashlib
from fastapi import FastAPI, HTTPException, Request

from config import config
from database import update_user_paid
from services.email_service import send_payment_success_email

app = FastAPI()


async def _safe_update_user(telegram_id: str | None, tariff: str | None, email: str | None):
    if not telegram_id or not tariff:
        return

    update_user_paid(int(telegram_id), tariff)
    if email:
        # best effort
        await send_payment_success_email(email, tariff)
        return None
    return None


@app.post("/webhook/severpay")
async def severpay_webhook(request: Request):
    """Webhook для SeverPay"""
    data = await request.json()

    sign = data.get("sign")
    order_id = data.get("order_id")
    amount = data.get("amount")
    status = data.get("status")

    expected_raw = f"{order_id}:{amount}:{config.SEVERPAY_SECRET_KEY}"
    expected_sign = hashlib.md5(expected_raw.encode("utf-8")).hexdigest()
    if sign != expected_sign:
        raise HTTPException(status_code=401, detail="Invalid sign")

    if status == "paid":
        await _safe_update_user(
            telegram_id=str(data.get("metadata_telegram_id")),
            tariff=data.get("metadata_tariff"),
            email=data.get("email"),
        )

    return {"status": "ok"}


@app.post("/webhook/cryptobot")
async def cryptobot_webhook(request: Request):
    """Webhook для CryptoBot"""
    data = await request.json()

    # Упрощенная проверка токена из заголовка
    token = request.headers.get("Crypto-Pay-API-Token")
    if token != config.CRYPTOBOT_TOKEN:
        raise HTTPException(status_code=401, detail="Invalid token")

    if data.get("status") == "paid":
        await _safe_update_user(
            telegram_id=str(data.get("telegram_id")),
            tariff=data.get("tariff"),
            email=data.get("email"),
        )

    return {"status": "ok"}


@app.post("/webhook/freekassa")
async def freekassa_webhook(request: Request):
    """Webhook для FreeKassa"""
    form = await request.form()

    merchant_id = str(form.get("MERCHANT_ID"))
    amount = str(form.get("AMOUNT"))
    order_id = str(form.get("MERCHANT_ORDER_ID"))
    sign = str(form.get("SIGN"))

    expected_raw = f"{merchant_id}:{amount}:{config.FREEKASSA_SECRET_2}:{order_id}"
    expected_sign = hashlib.md5(expected_raw.encode("utf-8")).hexdigest()
    if sign.lower() != expected_sign.lower():
        raise HTTPException(status_code=401, detail="Invalid sign")

    await _safe_update_user(
        telegram_id=str(form.get("us_telegram_id")),
        tariff=form.get("us_tariff"),
        email=form.get("email"),
    )

    return "YES"
