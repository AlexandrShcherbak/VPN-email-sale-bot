from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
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

def payment_keyboard(payment_link: str) -> InlineKeyboardMarkup:
    """Клавиатура с ссылкой на оплату"""
    builder = InlineKeyboardBuilder()
    builder.button(text="💳 Перейти к оплате", url=payment_link)
    builder.button(text="✅ Проверить оплату", callback_data="check_payment")
    builder.adjust(1)
    return builder.as_markup()

def back_keyboard() -> InlineKeyboardMarkup:
    """Клавиатура с кнопкой назад"""
    builder = InlineKeyboardBuilder()
    builder.button(text="◀️ Назад", callback_data="back_to_menu")
    return builder.as_markup()