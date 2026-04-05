from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup


class RegisterState(StatesGroup):
    name = State()
    surname = State()
    age = State()
    phone = State()


router = Router()


@router.message(F.text == "Register")
async def register_start(msg: Message, state: FSMContext):
    await msg.answer("Registratsiyadan o'tish uchun ismingizni yozing:")
    await state.set_state(RegisterState.name)


@router.message(RegisterState.name)
async def get_name(msg: Message, state: FSMContext):
    await state.update_data(name=msg.text)
    await msg.answer("Familyangizni kiriting:")
    await state.set_state(RegisterState.surname)


@router.message(RegisterState.surname)
async def get_surname(msg: Message, state: FSMContext):
    await state.update_data(surname=msg.text)
    await msg.answer("Yoshingizni kiriting:")
    await state.set_state(RegisterState.age)


@router.message(RegisterState.age)
async def get_age(msg: Message, state: FSMContext):
    await state.update_data(age=int(msg.text))
    await msg.answer("Telefon raqamingizni kiriting:")
    await state.set_state(RegisterState.phone)


@router.message(RegisterState.phone)
async def get_phone(msg: Message, state: FSMContext):
    await state.update_data(phone=msg.text)

    data = await state.get_data()

    await msg.answer(
        f"Ma'lumotlaringiz:\n"
        f"Ismingiz: {data['name']}\n"
        f"Familyangiz: {data['surname']}\n"
        f"Yoshingiz: {data['age']}\n"
        f"Telefon: {data['phone']}"
    )

    await state.clear()