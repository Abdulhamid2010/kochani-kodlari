from aiogram import Router, F
from aiogram.types import Message
from filters.adminfilter import RoleFilter

router = Router()

@router.message(F.text == " Reklama yuborish", RoleFilter("admin"))
async def ask_broadcast(msg: Message):
    await msg.answer("Reklama matnini yoki rasm yuboring:")


@router.message(RoleFilter("admin"))
async def send_broadcast(msg: Message):
    db = msg.bot.db
    users = await db.get_users()

    for user in users:
        try:
            if msg.photo:
                await msg.bot.send_photo(
                    user["telegram_id"],
                    msg.photo[-1].file_id,
                    caption=msg.caption
                )
            else:
                await msg.bot.send_message(
                    user["telegram_id"],
                    msg.text
                )
        except:
            pass

    await msg.answer("Reklama yuborildi!")