from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
def admin_panel():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Users")],        
            [KeyboardButton(text="Products")],     
            [KeyboardButton(text="Broadcast")],   
            [KeyboardButton(text="Back to menu")]  
        ],
        resize_keyboard=True
    )
def back_reply_kb():
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton("Orqaga")]],
        resize_keyboard=True
    )
def users_inline(users):
    keyboard = []
    for user in users:
        keyboard.append([InlineKeyboardButton(
            text=f"{user['name']} {user['surname']} ({user['role']})",
            callback_data=f"user_{user['id']}"
        )])
    return InlineKeyboardMarkup(inline_keyboard=keyboard)
def user_action(user_id):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="Admin", callback_data=f"changeto_admin_{user_id}"),
                InlineKeyboardButton(text="User", callback_data=f"changeto_user_{user_id}")
            ]
        ]
    )
def product_inline(products):
    keyboard = []
    for p in products:
        keyboard.append([InlineKeyboardButton(
            text=f"{p['name']} ({p['price']} so'm)",
            callback_data=f"product_{p['id']}"
        )])
    return InlineKeyboardMarkup(inline_keyboard=keyboard)
def product_action(product_id):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="Edit", callback_data=f"edit_product_{product_id}"),
                InlineKeyboardButton(text=" Delete", callback_data=f"delete_product_{product_id}")
            ]
        ]
    )
def product_detail_kb(product_id):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Savatchaga qo‘shish", callback_data=f"addcart_{product_id}")]
        ]
    )
def cart_kb():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Buyurtma qilish", callback_data="checkout")],
            [InlineKeyboardButton(text="Tozalash", callback_data="clear_cart")]
        ]
    )
def back_kb():
    return InlineKeyboardMarkup(
        inline_keyboard=[[InlineKeyboardButton("⬅ Orqaga", callback_data="back")]]
    )