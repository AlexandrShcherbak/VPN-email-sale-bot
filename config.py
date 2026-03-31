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
    
    # Платежи
    YOKASSA_SHOP_ID = os.getenv("YOKASSA_SHOP_ID")
    YOKASSA_SECRET_KEY = os.getenv("YOKASSA_SECRET_KEY")
    STRIPE_API_KEY = os.getenv("STRIPE_API_KEY")
    STRIPE_WEBHOOK_SECRET = os.getenv("STRIPE_WEBHOOK_SECRET")
    
    # База данных
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///bot.db")
    
    # Webhook
    WEBHOOK_URL = os.getenv("WEBHOOK_URL")
    WEBHOOK_PORT = int(os.getenv("WEBHOOK_PORT", 8000))
    
    # Ссылки
    PDF_LINK = "https://yourdomain.com/vpn-guide.pdf"
    PAYMENT_LINK_START = "https://yourdomain.com/payment/start"
    CALENDAR_LINK = "https://calendly.com/your-link"
    
    # Тарифы
    PRICE_START = 5000  # рублей
    PRICE_TURNKEY = 100000  # рублей

config = Config()