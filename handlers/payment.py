from aiogram import Router, types
from keyboards import payment_keyboard
from config import config

router = Router()

@router.callback_query(lambda c: c.data == "buy_start")
async def buy_start(callback: types.CallbackQuery):
    text = (
        "💎 **Тариф «Старт» — 5 000₽**\n\n"
        "Что получишь:\n"
        "✅ Инструкция по запуску\n"
        "✅ Скрипт Telegram-бота\n"
        "✅ Скрипт сайта\n"
        "✅ Подключение платежей\n"
        "✅ 30 минут консультации\n\n"
        "👇 **Оплати по ссылке:**"
    )
    await callback.message.answer(
        text,
        reply_markup=payment_keyboard(config.PAYMENT_LINK_START),
        parse_mode="Markdown"
    )
    await callback.answer()

@router.callback_query(lambda c: c.data == "buy_turnkey")
async def buy_turnkey(callback: types.CallbackQuery):
    text = (
        "👑 **Тариф «Под ключ» — 100 000₽**\n\n"
        "Что получишь:\n"
        "✅ Всё из тарифа «Старт»\n"
        "✅ Полная настройка серверов за меня\n"
        "✅ Настройка бота и сайта под твой бренд\n"
        "✅ Договор с актом приёма-сдачи\n"
        "✅ 30 дней поддержки\n\n"
        "📅 **Запишись на консультацию:**\n"
        f"{config.CALENDAR_LINK}\n\n"
        "На консультации обсудим детали и подпишем договор."
    )
    await callback.message.answer(text, parse_mode="Markdown")
    await callback.answer()

@router.callback_query(lambda c: c.data == "check_payment")
async def check_payment(callback: types.CallbackQuery):
    # Здесь логика проверки платежа через API ЮKassa / Stripe
    await callback.message.answer(
        "⏳ Проверяю оплату...\n\n"
        "Если оплата прошла, материалы придут на почту в течение 15 минут.\n"
        "Если оплаты ещё нет — перейди по ссылке выше."
    )
    await callback.answer()

@router.callback_query(lambda c: c.data == "back_to_menu")
async def back_to_menu(callback: types.CallbackQuery):
    from handlers.start import start_command
    await start_command(callback.message)
    await callback.answer()