from aiogram import F, Router
from aiogram.types import Message
router = Router()
@router.message(F.text == "Profile")
async def profile(msg: Message, db):
    tg_id = msg.from_user.id
    data = await db.profile(tg_id)
    if not data:
        await msg.answer("Sizning profilingiz topilmadi.")
        return
    await msg.answer(
        f"Sizning ma'lumotlaringiz:\n"
        f"Ism: {data['name']}\n"
        f"Familya: {data['surname']}\n" 
        f"Yosh: {data['age']}\n"
        f"Telefon: {data['phone_number']}\n"
        f"Mansab: {data['role']}"
    )