from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery
from notesbot.LEXICON import LEXICON, get_note_txt
from notesbot.keyboards.inline import *
from notesbot.db.db import DataBaseApi
from notesbot.db.models import Priority
from aiogram.fsm.context import FSMContext
from notesbot.fsm.states import AppendNote
from notesbot.errors import UserExists


router = Router()

@router.message(CommandStart())
async def start(message: Message, api: DataBaseApi):
    telegram_id = message.from_user.id
    try:
        await api.create_user(telegram_id=telegram_id)
    # TODO: добавить нормальный обработчик для нихуя не деланья при последующем вводе /start
    except UserExists:
        pass

    text = LEXICON["start"]
    await message.answer(text=text, parse_mode="HTML", reply_markup=get_start_kb())

@router.callback_query(F.data == "back")
async def back_to_start(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    # TODO: придумать как нормально очищать стейты если они есть
    try:
        await state.clear()
    except Exception:
        pass

    text = LEXICON["start"]
    await callback.message.edit_text(text=text, parse_mode="HTML", reply_markup=get_start_kb())


@router.callback_query(F.data == "add_note")
async def add_note_name(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    await state.set_state(AppendNote.name)

    text = LEXICON["add_note_name"]
    await callback.message.edit_text(text=text, parse_mode="HTML", reply_markup=get_back_kb())

@router.message(AppendNote.name)
async def add_note_text(message: Message, state: FSMContext):
    # TODO: добавить кароче проверку для ебучего повторения имени
    await state.update_data(name=message.text)
    await state.set_state(AppendNote.text)

    text = LEXICON["add_note_text"]
    await message.answer(text=text, parse_mode="HTML", reply_markup=get_back_kb())

@router.message(AppendNote.text)
async def add_note_priority(message: Message, state: FSMContext):
    await state.update_data(text=message.text)
    await state.set_state(AppendNote.priority)

    text = LEXICON["add_note_priority"]
    await message.answer(text=text, parse_mode="HTML", reply_markup=get_priority_kb())

@router.callback_query(F.data.startswith("priority:"))
async def add_note_lastest(callback: CallbackQuery, state: FSMContext, api: DataBaseApi):
    await callback.answer()
    data = await state.get_data()
    await state.clear()
    telegram_id = callback.from_user.id
    name = data["name"]
    note_text = data["text"]
    priority = Priority(callback.data.split(':')[-1])

    try:
        await api.add_note(telegram_id=telegram_id, name=name, text=note_text, priority=priority)
    # TODO: добавить нормальный обработчик ошибки создания заметки и логгирование
    except Exception as error:
        await callback.message.answer(text="Ошибка добавления заметки", reply_markup=get_back_kb())

    # TODO: написать функцию для генерация текста заметки вместо обычного .format()
    text = LEXICON["add_note_latest"].format(name=name, text=note_text, priority=priority)
    await callback.message.edit_text(text=text, parse_mode="HTML", reply_markup=get_back_kb())



@router.callback_query(F.data.startswith("show_notes:"))
async def show_notes(callback: CallbackQuery, api: DataBaseApi):
    await callback.answer()
    page = int(callback.data.split(":")[1])
    telegram_id = callback.from_user.id

    notes = await api.get_notes_sorted_priority(telegram_id, page=page)
    if not notes:
        text = LEXICON["empty_notes"]
        await callback.message.edit_text(text=text, parse_mode="HTML", reply_markup=get_back_kb())
        return

    text = LEXICON["show_notes"]
    await callback.message.edit_text(text=text, parse_mode="HTML", reply_markup=get_notes_kb(notes=notes, page=page))

# TODO: добавить защиту от исскуственного вызова callback с чужой заметкой
@router.callback_query(F.data.startswith("note:"))
async def get_note(callback: CallbackQuery, api: DataBaseApi):
    await callback.answer()
    note_id = int(callback.data.split(":")[1])
    note = await api.get_note(note_id)
    if not note:
        await callback.message.edit_text(text="Ошибка, заметка не найдена.", reply_markup=get_back_kb())
        return

    text = get_note_txt(name=note.text, priority=note.priority, text=note.text)
    await callback.message.edit_text(text=text, parse_mode="HTML", reply_markup=get_note_kb(id=note.id))


# TODO: добавить защиту от исскуственного вызова callback с чужой заметкой
@router.callback_query(F.data.startswith("delete:"))
async def delete_note(callback: CallbackQuery, api: DataBaseApi):
    await callback.answer()
    note_id = int(callback.data.split(":")[1])

    try:
        await api.delete_note(note_id)
    # TODO: нормально обработать ошибку удаления
    except Exception as error:
        await callback.message.edit_text(text="Не удалось удалить заметку.", reply_markup=get_back_kb())
        return

    text = LEXICON["delete"]
    await callback.message.edit_text(text=text, parse_mode="HTML", reply_markup=get_delete_kb())

