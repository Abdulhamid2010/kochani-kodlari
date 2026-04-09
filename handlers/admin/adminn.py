from aiogram import F, Router
from aiogram.types import Message, CallbackQuery

from keyboards.reply import admin_panel
from keyboards.inline import users_inline, user_action

router = Router()
ADMIN_ID = 6163218781
@router.message(F.text == "Admin panel")
async def admin_panel_view(msg: Message):
    if msg.from_user.id != ADMIN_ID:
        await msg.answer("Siz admin emassiz")
        return

    await msg.answer(
        text="Admin panelga xush kelibsiz",
        reply_markup=admin_panel()
    )
@router.message(F.text == " Users")
async def show_users(msg: Message):
    if msg.from_user.id != ADMIN_ID:
        return

    db = msg.bot.db
    users = await db.get_users()

    if not users:
        await msg.answer("Foydalanuvchilar topilmadi ")
        return

    await msg.answer(
        text="Foydalanuvchilar royxati:",
        reply_markup=users_inline(users)
    )

@router.callback_query(F.data == "back_to_users")
async def back_to_users(call: CallbackQuery):
    if call.from_user.id != ADMIN_ID:
        return

    db = call.bot.db
    users = await db.get_users()

    await call.message.answer(
        " Foydalanuvchilar:",
        reply_markup=users_inline(users)
    )
    await call.answer()

@router.callback_query(F.data.startswith("user_"))
async def user_action_menu(call: CallbackQuery):
    if call.from_user.id != ADMIN_ID:
        return

    user_id = int(call.data.split("_")[1])

    await call.message.answer(
        text="User rolini tanlang:",
        reply_markup=user_action(user_id)
    )
    await call.answer()
@router.callback_query(F.data.startswith("changeto_"))
async def change_user_role(call: CallbackQuery):
    if call.from_user.id != ADMIN_ID:
        return

    db = call.bot.db

    _, role, user_id = call.data.split("_")
    user_id = int(user_id)

    await db.update_role(user_id, role)

    await call.message.answer(f"Role ozgartirildi: {role}")
    await call.answer()

@router.message(F.text == " Barcha buyurtmalar")
async def all_orders(msg: Message):
    if msg.from_user.id != ADMIN_ID:
        return

    db = msg.bot.db
    orders = await db.get_all_orders()

    if not orders:
        await msg.answer("Buyurtmalar yoq ")
        return

    text = "Barcha buyurtmalar:\n\n"

    for order in orders:
        text += f"ID: {order['order_id']}\n"
        text += f" {order['total']} so‘m\n"
        text += f" Status: {order.get('status', 'yangi')}\n"
        text += "----------------------\n"

    await msg.answer(text)