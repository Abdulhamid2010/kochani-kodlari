from aiogram import Router
from aiogram.types import Message
from aiogram.filters import CommandStart
from keyboards.reply import main_menu
router = Router()
@router.message(CommandStart())
async def start(msg: Message):
    db = msg.bot.db
    exists = await db.is_user_exists(msg.from_user.id)
    if not exists:
        await msg.answer("Ro'yxatdan o'tish uchun /start bosing")
        return
    await msg.answer("Xush kelibsiz ", reply_markup=main_menu())