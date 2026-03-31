from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder


def main_menu_keyboard() -> InlineKeyboardMarkup:
    """Главное меню"""
    builder = InlineKeyboardBuilder()
    builder.button(text="📕 Получить PDF-гид бесплатно", callback_data="get_pdf")
    builder.button(text="💎 Купить готовое решение (5 000₽)", callback_data="buy_start")
    builder.button(text="👑 Запуститься под ключ (100 000₽)", callback_data="buy_turnkey")
    builder.adjust(1)
    return builder.as_markup()


def pdf_sent_keyboard() -> InlineKeyboardMarkup:
    """Клавиатура после отправки PDF"""
    builder = InlineKeyboardBuilder()
    builder.button(text="💎 Купить готовое решение", callback_data="buy_start")
    builder.button(text="👑 Запуститься под ключ", callback_data="buy_turnkey")
    builder.adjust(1)
    return builder.as_markup()


def payment_keyboard(payment_links: dict[str, str]) -> InlineKeyboardMarkup:
    """Клавиатура с несколькими вариантами оплаты"""
    builder = InlineKeyboardBuilder()

    severpay_link = payment_links.get("severpay")
    cryptobot_link = payment_links.get("cryptobot")
    freekassa_link = payment_links.get("freekassa")

    if severpay_link:
        builder.button(text="💳 Оплатить через SeverPay", url=severpay_link)
    if cryptobot_link:
        builder.button(text="🪙 Оплатить через CryptoBot", url=cryptobot_link)
    if freekassa_link:
        builder.button(text="🏦 Оплатить через FreeKassa", url=freekassa_link)

    builder.button(text="✅ Проверить оплату", callback_data="check_payment")
    builder.adjust(1)
    return builder.as_markup()


def back_keyboard() -> InlineKeyboardMarkup:
    """Клавиатура с кнопкой назад"""
    builder = InlineKeyboardBuilder()
    builder.button(text="◀️ Назад", callback_data="back_to_menu")
    return builder.as_markup()
