from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery
from notesbot.LEXICON import LEXICON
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
    except UserExists:
        pass

    text = LEXICON["start"]
    await message.answer(text=text, parse_mode="HTML", reply_markup=get_start_kb())

@router.callback_query(F.data == "back")
async def back_to_start(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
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
    except Exception as error:
        await callback.message.answer(text="Ошибка добавления заметки", reply_markup=get_back_kb())

    text = LEXICON["add_note_latest"].format(name=name, text=note_text, priority=priority)
    await callback.message.edit_text(text=text, parse_mode="HTML", reply_markup=get_back_kb())