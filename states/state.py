from aiogram.fsm.state import State,StatesGroup

class Reegister(StatesGroup):
    name=State()
    surname=State()
    age=State()
    phone_number=State()
