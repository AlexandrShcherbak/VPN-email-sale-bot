import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    # Telegram
    BOT_TOKEN = os.getenv("BOT_TOKEN")

    # Email рассылка
    SENDPULSE_API_KEY = os.getenv("SENDPULSE_API_KEY")
    SENDPULSE_USER_ID = os.getenv("SENDPULSE_USER_ID")
    SENDPULSE_SENDER_EMAIL = os.getenv("SENDPULSE_SENDER_EMAIL")
    SENDPULSE_SENDER_NAME = os.getenv("SENDPULSE_SENDER_NAME")
    SENDPULSE_LIST_ID = os.getenv("SENDPULSE_LIST_ID")

    # GetCourse
    GETCOURSE_API_KEY = os.getenv("GETCOURSE_API_KEY")
    GETCOURSE_ACCOUNT_ID = os.getenv("GETCOURSE_ACCOUNT_ID")

    # Платежи: SeverPay
    SEVERPAY_MERCHANT_ID = os.getenv("SEVERPAY_MERCHANT_ID")
    SEVERPAY_SECRET_KEY = os.getenv("SEVERPAY_SECRET_KEY")
    SEVERPAY_SUCCESS_URL = os.getenv("SEVERPAY_SUCCESS_URL")
    SEVERPAY_FAIL_URL = os.getenv("SEVERPAY_FAIL_URL")

    # Платежи: CryptoBot
    CRYPTOBOT_TOKEN = os.getenv("CRYPTOBOT_TOKEN")
    CRYPTOBOT_ASSET = os.getenv("CRYPTOBOT_ASSET", "USDT")

    # Платежи: FreeKassa
    FREEKASSA_MERCHANT_ID = os.getenv("FREEKASSA_MERCHANT_ID")
    FREEKASSA_SECRET_1 = os.getenv("FREEKASSA_SECRET_1")
    FREEKASSA_SECRET_2 = os.getenv("FREEKASSA_SECRET_2")

    # База данных
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///bot.db")

    # Webhook
    WEBHOOK_URL = os.getenv("WEBHOOK_URL")
    WEBHOOK_PORT = int(os.getenv("WEBHOOK_PORT", 8000))

    # Ссылки
    PDF_LINK = os.getenv("PDF_LINK", "https://yourdomain.com/vpn-guide.pdf")
    CALENDAR_LINK = os.getenv("CALENDAR_LINK", "https://calendly.com/your-link")

    # Тарифы
    PRICE_START = int(os.getenv("PRICE_START", 5000))
    PRICE_TURNKEY = int(os.getenv("PRICE_TURNKEY", 100000))


config = Config()
