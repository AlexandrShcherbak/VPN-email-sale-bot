import asyncio
import logging
from aiogram import Bot, Dispatcher
from config import config
from database import init_db
from handlers import start, pdf, payment

logging.basicConfig(level=logging.INFO)

async def main():
    # Инициализация базы данных
    init_db()
    
    # Создание бота и диспетчера
    bot = Bot(token=config.BOT_TOKEN)
    dp = Dispatcher()
    
    # Подключение роутеров
    dp.include_router(start.router)
    dp.include_router(pdf.router)
    dp.include_router(payment.router)
    
    # Запуск поллинга
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())