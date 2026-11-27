from aiogram.fsm.state import State, StatesGroup

class AppendNote(StatesGroup):
    name = State()
    text = State()
    priority = State()