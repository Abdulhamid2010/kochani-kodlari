from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
def back_to_menu_kb():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Orqaga", callback_data="back_to_menu")]
        ]
    )
def users_inline(users):
    keyboard = []
    for user in users:
        keyboard.append([
            InlineKeyboardButton(
                text=f"{user['name']} {user['surname']} ({user['role']})",
                callback_data=f"user_{user['id']}"
            )
        ])
    return InlineKeyboardMarkup(inline_keyboard=keyboard)
def user_action(user_id):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="Admin", callback_data=f"changeto_admin_{user_id}"),
                InlineKeyboardButton(text="User", callback_data=f"changeto_user_{user_id}")
            ],
            [
                InlineKeyboardButton(text="Orqaga", callback_data="back_to_users")
            ]
        ]
    )
def product_inline(products):
    keyboard = []
    for p in products:
        keyboard.append([
            InlineKeyboardButton(
                text=f"{p['name']} ({p['price']} so'm)",
                callback_data=f"product_{p['id']}"
            )
        ])
    return InlineKeyboardMarkup(inline_keyboard=keyboard)
def product_action(product_id):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="Edit", callback_data=f"edit_product_{product_id}"),
                InlineKeyboardButton(text="Delete", callback_data=f"delete_product_{product_id}")
            ],
            [
                InlineKeyboardButton(text="Orqaga", callback_data="back_to_products")
            ]
        ]
    )
def product_detail_kb(product_id):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="Savatchaga qoshish",
                    callback_data=f"addcart_{product_id}"
                )
            ],
            [
                InlineKeyboardButton(
                    text="Orqaga",
                    callback_data="back_to_products"
                )
            ]
        ]
    )
def cart_kb():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="Buyurtma qilish",
                    callback_data="checkout"
                )
            ],
            [
                InlineKeyboardButton(
                    text="Tozalash",
                    callback_data="clear_cart"
                )
            ],
            [
                InlineKeyboardButton(
                    text="Orqaga",
                    callback_data="back_to_products"
                )
            ]
        ]
    )