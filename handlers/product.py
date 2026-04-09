from aiogram import F, Router
from aiogram.types import Message, CallbackQuery
from keyboards.inline import product_inline, product_detail_kb, cart_kb

router = Router()

@router.message(F.text == "Mahsulotlar")
async def show_products(msg: Message):
    db = msg.bot.db
    products = await db.get_products()

    if not products:
        await msg.answer("Mahsulotlar yoq ")
        return
    await msg.answer("Mahsulotlar", reply_markup=product_inline(products))
@router.callback_query(F.data.startswith("product_"))
async def product_detail(call: CallbackQuery):
    db = call.bot.db
    product_id = int(call.data.split("_")[1])
    product = await db.get_product(product_id)
    await call.message.answer(
        f"{product['name']}\n{product['price']} so‘m",
        reply_markup=product_detail_kb(product_id)
    )
@router.callback_query(F.data.startswith("addcart_"))
async def add_to_cart(call: CallbackQuery):
    db = call.bot.db
    product_id = int(call.data.split("_")[1])

    await db.add_to_cart(call.from_user.id, product_id)
    await call.answer("Savatchaga qoshildi ")


@router.message(F.text == "Savatcha")
async def view_cart(msg: Message):
    db = msg.bot.db
    items = await db.get_cart(msg.from_user.id)
    if not items:
        await msg.answer("Savatcha bosh")
        return

    text = "Savatcha:\n\n"
    total = 0

    for item in items:
        text += f"{item['name']} - {item['price']} so‘m\n"
        total += item['price']

    text += f"\nJami: {total} som"
    await msg.answer(text, reply_markup=cart_kb())
@router.callback_query(F.data == "clear_cart")
async def clear_cart(call: CallbackQuery):
    db = call.bot.db
    await db.clear_cart(call.from_user.id)
    await call.message.answer("Savatcha tozalandi ")
@router.callback_query(F.data == "checkout")
async def checkout(call: CallbackQuery):
    db = call.bot.db
    user_id = call.from_user.i
    items = await db.get_cart(user_id)
    if not items:
        await call.answer("Savatcha bosh ")
        return
    total = sum(item['price'] for item in items)
    await db.create_order(user_id, total, items)
    await db.clear_cart(user_id)
    await call.message.answer(f" Buyurtma qabul qilindi!\n {total} som")