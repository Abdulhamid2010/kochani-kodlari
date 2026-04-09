from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
def main_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Mahsulotlar")],
            [KeyboardButton(text=" Savatcha")],
            [KeyboardButton(text="Buyurtmalarim")],
            [KeyboardButton(text=" Admin panel")]
        ],
        resize_keyboard=True
    )
def admin_panel():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text=" Users")],
            [KeyboardButton(text=" Reklama yuborish")],
            [KeyboardButton(text=" Barcha buyurtmalar")],
            [KeyboardButton(text=" Orqaga")]
        ],
        resize_keyboard=True
    )
def back_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Orqaga")]
        ],
        resize_keyboard=True
    )