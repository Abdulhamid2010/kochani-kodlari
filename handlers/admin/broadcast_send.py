from aiogram import Router, F
from aiogram.types import Message
from filters.adminfilter import RoleFilter
from loarder import db, bot 

router = Router()
@router.message(RoleFilter('admin'))
async def send_broadcast(msg: Message):
    users = await db.get_users()
    count = 0

    for user in users:
        try:
            if msg.photo:
                await bot.send_photo(
                    chat_id=user['telegram_id'],
                    photo=msg.photo[-1].file_id,
                    caption=msg.caption or ""
                )
            else:
                await bot.send_message(
                    chat_id=user['telegram_id'],
                    text=msg.text
                )
            count += 1
        except Exception as e:
            print(f"Xato {user['telegram_id']} ga jo'natishda: {e}")

    await msg.answer(f"Reklama {count} foydalanuvchiga yuborildi.")