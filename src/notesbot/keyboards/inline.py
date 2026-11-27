from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from notesbot.db.models import Note


# TODO: добавить везде премиальные тг смайлики
def get_start_kb() -> InlineKeyboardMarkup:
    keyboard = InlineKeyboardBuilder()

    keyboard.row(InlineKeyboardButton(text="📂 Показать заметки 📂", callback_data="show_notes:1", style="primary"))
    keyboard.row(InlineKeyboardButton(text="️➕ Добавить заметку ➕", callback_data="add_note", style="primary"))


    return keyboard.as_markup()

def get_back_kb() -> InlineKeyboardMarkup:
    keyboard = InlineKeyboardBuilder()

    keyboard.row(InlineKeyboardButton(text="🔙 Назад", callback_data="back", style="danger"))

    return keyboard.as_markup()


def get_priority_kb() -> InlineKeyboardMarkup:
    keyboard = InlineKeyboardBuilder()

    keyboard.row(InlineKeyboardButton(text="🔴 Высокий 🔴", callback_data="priority:high", style="danger"))
    keyboard.row(InlineKeyboardButton(text="🟡 Средний 🟡", callback_data="priority:medium", style="primary"))
    keyboard.row(InlineKeyboardButton(text="🟢 Низкий  🟢", callback_data="priority:low", style="success"))

    return keyboard.as_markup()

def get_notes_kb(notes: list[Note], page: int) -> InlineKeyboardMarkup:
    keyboard = InlineKeyboardBuilder()

    for note in notes:
        keyboard.row(InlineKeyboardButton(text=f"[{note.priority}] {note.name}", callback_data=f"note:{note.id}", style="primary"))

    buttons = []
    if page > 1:
        buttons.append(InlineKeyboardButton(text="Назад", callback_data=f"show_notes:{page - 1}", style="primary"))
    # TODO: пофиксить костыль с лимитом
    if len(notes) == 7:
        buttons.append(InlineKeyboardButton(text="Дальше", callback_data=f"show_notes:{page + 1}", style="primary"))
    keyboard.row(*buttons)
    
    keyboard.row(InlineKeyboardButton(text="🔙 Назад", callback_data="back", style="danger"))

    return keyboard.as_markup()

def get_note_kb(id: int) -> InlineKeyboardMarkup:
    keyboard = InlineKeyboardBuilder()

    keyboard.row(InlineKeyboardButton(text="🗑️ Удалить заметку 🗑️", callback_data=f"delete:{id}", style="danger"))
    keyboard.row(InlineKeyboardButton(text="🔙 Назад", callback_data="show_notes:1", style="danger"))

    return keyboard.as_markup()

def get_delete_kb() -> InlineKeyboardMarkup:
    keyboard = InlineKeyboardBuilder()

    keyboard.row(InlineKeyboardButton(text="🔙 Назад к заметкам", callback_data="show_notes:1", style="danger"))
    keyboard.row(InlineKeyboardButton(text="🔙 Назад в меню", callback_data="back", style="danger"))

    return keyboard.as_markup()