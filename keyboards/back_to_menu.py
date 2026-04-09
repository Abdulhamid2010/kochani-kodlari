from aiogram import F, Router
from aiogram.types import Message
from filters.adminfilter import RoleFilter
router = Router()
@router.message(F.text == "Reklama yuborish", RoleFilter("admin"))
async def start_broadcast(msg: Message, state):
    await msg.answer("Reklama matnini yoki rasmni yuboring. Hammaga jonatiladi.")
    await state.set_state("broadcasting")
@router.message(F.content_types == ["text", "photo"], RoleFilter("admin"))
async def send_broadcast(msg: Message, db, state):
    users = await db.get_users()
    count = 0

    if msg.content_type == "text":
        for user in users:
            try:
                await msg.bot.send_message(user_id=user["id"], text=msg.text)
                count += 1
            except:
                continue
    elif msg.content_type == "photo":
        for user in users:
            try:
                caption = msg.caption or ""
                await msg.bot.send_photo(chat_id=user["id"], photo=msg.photo[-1].file_id, caption=caption)
                count += 1
            except:
                continue
    await msg.answer(f"Reklama jonatildi {count} foydalanuvchiga")
    await state.clear()