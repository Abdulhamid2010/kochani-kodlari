from aiogram import Router, F
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from aiogram.fsm.context import FSMContext
from states.register import RegisterState
from keyboards.reply import main_menu
router = Router()
@router.message(F.text == "/start")
async def start_register(msg: Message, state: FSMContext):
    db = msg.bot.db
    exists = await db.is_user_exists(msg.from_user.id)
    if exists:
        await msg.answer("Siz allaqachon ro'yxatdan o'tgansiz ", reply_markup=main_menu())
        return
    await msg.answer("Ismingizni kiriting:")
    await state.set_state(RegisterState.name)
@router.message(RegisterState.name)
async def get_name(msg: Message, state: FSMContext):
    await state.update_data(name=msg.text)
    await msg.answer("Familiyangizni kiriting:")
    await state.set_state(RegisterState.surname)
@router.message(RegisterState.surname)
async def get_surname(msg: Message, state: FSMContext):
    await state.update_data(surname=msg.text)
    await msg.answer("Yoshingizni kiriting:")
    await state.set_state(RegisterState.age)
@router.message(RegisterState.age)
async def get_age(msg: Message, state: FSMContext):
    if not msg.text.isdigit():
        await msg.answer("Faqat son kiriting")
        return
    await state.update_data(age=int(msg.text))

    phone_kb = ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text="Raqam yuborish", request_contact=True)]],
        resize_keyboard=True
    )
    await msg.answer("Telefon raqamingizni yuboring:", reply_markup=phone_kb)
    await state.set_state(RegisterState.phone)
@router.message(RegisterState.phone, F.contact)
async def get_phone(msg: Message, state: FSMContext):
    data = await state.get_data()
    db = msg.bot.db

    await db.add_user(
        telegram_id=msg.from_user.id,
        name=data["name"],
        surname=data["surname"],
        age=data["age"],
        phone_number=msg.contact.phone_number
    )

    await msg.answer("Ro'yxatdan o'tdingiz!", reply_markup=main_menu())
    await state.clear()