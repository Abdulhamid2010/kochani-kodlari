from aiogram import Router, F
from aiogram.types import Message

router = Router()
@router.message(F.text == "Buyurtmalarim")
async def my_orders(msg: Message):
    db = msg.bot.db
    user_id = msg.from_user.id
    orders = await db.get_user_orders(user_id)
    if not orders:
        await msg.answer("📦izda hali buyurtmalar yoq")
        return

    text = "Sizning buyurtmalaringiz:\n\n"

    for order in orders:
        text += f"Buyurtma #{order['order_id']}\n"
        text += f"Jami: {order['total']} som\n"
        text += f"Status: {order['status']}\n"
        products = order["products"]
        if isinstance(products, str):
            import json
            products = json.loads(products)

        for p in products:
            if isinstance(p, dict):
                text += f"   • {p.get('name', 'Nomalum')} ({p.get('price', 0)} som)\n"
            else:
                text += f"   • {p}\n"

        text += "\n"

    await msg.answer(text)