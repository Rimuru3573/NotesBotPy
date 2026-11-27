from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

def get_start_kb() -> InlineKeyboardMarkup:
    keyboard = InlineKeyboardBuilder()

    keyboard.row(InlineKeyboardButton(text="📂 Показать заметки 📂", callback_data="show_notes"))
    keyboard.row(InlineKeyboardButton(text="️➕ Добавить заметку ➕", callback_data="add_note"))


    return keyboard.as_markup()

def get_back_kb() -> InlineKeyboardMarkup:
    keyboard = InlineKeyboardBuilder()

    keyboard.row(InlineKeyboardButton(text="🔙 Назад", callback_data="back"))

    return keyboard.as_markup()


def get_priority_kb() -> InlineKeyboardMarkup:
    keyboard = InlineKeyboardBuilder()

    keyboard.row(InlineKeyboardButton(text="🔴 Высокий 🔴", callback_data="priority:high"))
    keyboard.row(InlineKeyboardButton(text="🟡 Средний 🟡", callback_data="priority:medium"))
    keyboard.row(InlineKeyboardButton(text="🟢 Низкий  🟢", callback_data="priority:low"))

    return keyboard.as_markup()