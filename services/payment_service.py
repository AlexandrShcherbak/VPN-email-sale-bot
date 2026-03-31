import hashlib
from urllib.parse import urlencode

from config import config


SUPPORTED_PAYMENT_SYSTEMS = ("severpay", "cryptobot", "freekassa")


def _ensure_value(value: str | None, name: str):
    if not value:
        raise ValueError(f"Не задан параметр {name} в .env")


def _build_order_id(telegram_id: int, tariff: str, provider: str) -> str:
    return f"{provider}_{tariff}_{telegram_id}"


def _build_description(tariff: str) -> str:
    return "VPN bot — тариф Старт" if tariff == "start" else "VPN bot — тариф Под ключ"


def get_tariff_amount(tariff: str) -> int:
    if tariff == "start":
        return config.PRICE_START
    if tariff == "turnkey":
        return config.PRICE_TURNKEY
    raise ValueError("Неизвестный тариф")


def build_severpay_url(telegram_id: int, tariff: str) -> str:
    _ensure_value(config.SEVERPAY_MERCHANT_ID, "SEVERPAY_MERCHANT_ID")
    _ensure_value(config.SEVERPAY_SECRET_KEY, "SEVERPAY_SECRET_KEY")

    amount = get_tariff_amount(tariff)
    order_id = _build_order_id(telegram_id, tariff, "severpay")
    description = _build_description(tariff)

    sign_raw = f"{config.SEVERPAY_MERCHANT_ID}:{amount}:{config.SEVERPAY_SECRET_KEY}:{order_id}"
    sign = hashlib.md5(sign_raw.encode("utf-8")).hexdigest()

    query = {
        "merchant_id": config.SEVERPAY_MERCHANT_ID,
        "amount": amount,
        "order_id": order_id,
        "description": description,
        "success_url": config.SEVERPAY_SUCCESS_URL,
        "fail_url": config.SEVERPAY_FAIL_URL,
        "sign": sign,
        "metadata_telegram_id": telegram_id,
        "metadata_tariff": tariff,
    }
    return f"https://pay.severpay.io/checkout?{urlencode(query)}"


def build_cryptobot_url(telegram_id: int, tariff: str) -> str:
    _ensure_value(config.CRYPTOBOT_TOKEN, "CRYPTOBOT_TOKEN")

    amount = get_tariff_amount(tariff)
    order_id = _build_order_id(telegram_id, tariff, "cryptobot")
    description = _build_description(tariff)

    payload = {
        "token": config.CRYPTOBOT_TOKEN,
        "amount": amount,
        "asset": config.CRYPTOBOT_ASSET,
        "description": description,
        "payload": order_id,
        "telegram_id": telegram_id,
        "tariff": tariff,
    }
    return f"https://t.me/CryptoBot?start=invoice_{urlencode(payload)}"


def build_freekassa_url(telegram_id: int, tariff: str) -> str:
    _ensure_value(config.FREEKASSA_MERCHANT_ID, "FREEKASSA_MERCHANT_ID")
    _ensure_value(config.FREEKASSA_SECRET_1, "FREEKASSA_SECRET_1")

    amount = get_tariff_amount(tariff)
    order_id = _build_order_id(telegram_id, tariff, "freekassa")
    sign_raw = f"{config.FREEKASSA_MERCHANT_ID}:{amount}:{config.FREEKASSA_SECRET_1}:{order_id}"
    sign = hashlib.md5(sign_raw.encode("utf-8")).hexdigest()

    query = {
        "m": config.FREEKASSA_MERCHANT_ID,
        "oa": amount,
        "o": order_id,
        "s": sign,
        "us_telegram_id": telegram_id,
        "us_tariff": tariff,
    }
    return f"https://pay.freekassa.ru/?{urlencode(query)}"


def build_payment_links(telegram_id: int, tariff: str) -> dict[str, str]:
    return {
        "severpay": build_severpay_url(telegram_id, tariff),
        "cryptobot": build_cryptobot_url(telegram_id, tariff),
        "freekassa": build_freekassa_url(telegram_id, tariff),
    }
