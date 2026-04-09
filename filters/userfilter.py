from aiogram.filters import BaseFilter

class UserFilter(BaseFilter):
    async def __call__(self, message):
        db = message.bot.db
        role = await db.get_user_role(message.from_user.id)
        return role == "user"