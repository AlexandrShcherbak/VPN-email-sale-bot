from aiogram import Router, types
from aiogram.filters import Command
from keyboards import main_menu_keyboard
from database import get_user, create_user

router = Router()

@router.message(Command("start"))
async def start_command(message: types.Message):
    user_id = message.from_user.id
    user = get_user(user_id)
    
    if not user:
        create_user(
            telegram_id=user_id,
            username=message.from_user.username,
            first_name=message.from_user.first_name,
            last_name=message.from_user.last_name
        )
    
    text = (
        "🚀 **Привет! Я помогу тебе запустить VPN-бизнес.**\n\n"
        "Выбери вариант ниже 👇\n\n"
        "📕 **PDF-гид** — бесплатно, 10 шагов к запуску\n"
        "💎 **Старт** — готовое решение за 5 000₽\n"
        "👑 **Под ключ** — полная настройка за меня\n\n"
        "⚠️ *Важно:* после выбора PDF я попрошу email — это нужно, чтобы отправить тебе полный гайд и добавить в рассылку с полезными материалами.*"
    )
    
    await message.answer(text, reply_markup=main_menu_keyboard(), parse_mode="Markdown")