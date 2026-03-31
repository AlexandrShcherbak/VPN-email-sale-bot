from aiogram import Router, types

from config import config
from keyboards import payment_keyboard
from services.payment_service import build_payment_links

router = Router()


@router.callback_query(lambda c: c.data == "buy_start")
async def buy_start(callback: types.CallbackQuery):
    text = (
        f"💎 **Тариф «Старт» — {config.PRICE_START:,}₽**\n\n"
        "Что получишь:\n"
        "✅ Инструкция по запуску\n"
        "✅ Скрипт Telegram-бота\n"
        "✅ Скрипт сайта\n"
        "✅ Подключение платежей\n"
        "✅ 30 минут консультации\n\n"
        "👇 **Выбери удобную платежную систему:**"
    )

    try:
        links = build_payment_links(callback.from_user.id, tariff="start")
    except ValueError as exc:
        await callback.message.answer(f"❌ Ошибка конфигурации оплат: {exc}")
        await callback.answer()
        return

    await callback.message.answer(
        text,
        reply_markup=payment_keyboard(links),
        parse_mode="Markdown",
    )
    await callback.answer()


@router.callback_query(lambda c: c.data == "buy_turnkey")
async def buy_turnkey(callback: types.CallbackQuery):
    text = (
        f"👑 **Тариф «Под ключ» — {config.PRICE_TURNKEY:,}₽**\n\n"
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
    await callback.message.answer(
        "⏳ Проверяю оплату по SeverPay / CryptoBot / FreeKassa...\n\n"
        "Если оплата прошла, материалы придут на почту в течение 15 минут.\n"
        "Если оплаты ещё нет — попробуй обновить статус через 1-2 минуты."
    )
    await callback.answer()


@router.callback_query(lambda c: c.data == "back_to_menu")
async def back_to_menu(callback: types.CallbackQuery):
    from handlers.start import start_command

    await start_command(callback.message)
    await callback.answer()
