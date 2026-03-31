from aiogram import Router, types
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import FSInputFile
from keyboards import pdf_sent_keyboard
from database import update_user_email, get_user
from services.email_service import add_to_email_list
from config import config

router = Router()

class EmailState(StatesGroup):
    waiting_for_email = State()

@router.callback_query(lambda c: c.data == "get_pdf")
async def get_pdf_callback(callback: types.CallbackQuery, state: FSMContext):
    await callback.message.answer(
        "📕 **Отлично!**\n\n"
        "Скачай PDF-гид по ссылке ниже:\n"
        f"{config.PDF_LINK}\n\n"
        "📧 **А теперь важный шаг:**\n"
        "Оставь свой email, чтобы я мог:\n"
        "— отправить тебе PDF на почту (на случай, если потеряешь)\n"
        "— добавить в рассылку с пошаговыми инструкциями\n"
        "— прислать бонусные материалы\n\n"
        "✍️ **Напиши свой email в ответ на это сообщение:**"
    )
    await state.set_state(EmailState.waiting_for_email)
    await callback.answer()

@router.message(EmailState.waiting_for_email)
async def save_email(message: types.Message, state: FSMContext):
    email = message.text.strip()
    
    # Простая валидация email
    if "@" not in email or "." not in email:
        await message.answer("❌ Это похоже на email? Напиши в формате: name@example.com")
        return
    
    # Сохраняем email в базу
    update_user_email(message.from_user.id, email)
    
    # Добавляем в email-рассылку (SendPulse / GetCourse)
    add_to_email_list(email, message.from_user.first_name)
    
    await message.answer(
        "✅ **Email сохранён!**\n\n"
        "Я отправил PDF на твою почту и добавил в рассылку.\n"
        "Следи за письмами — там будет:\n"
        "— пошаговая инструкция по запуску\n"
        "— скрипты и шаблоны\n"
        "— ответы на частые вопросы\n\n"
        "А сейчас можешь выбрать тариф, если хочешь запуститься быстрее 👇",
        reply_markup=pdf_sent_keyboard()
    )
    
    await state.clear()