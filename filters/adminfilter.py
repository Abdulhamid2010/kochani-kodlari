from aiogram.filters import BaseFilter

class RoleFilter(BaseFilter):
    def __init__(self, role: str):
        self.role = role

    async def __call__(self, message):
        db = message.bot.db
        user_role = await db.get_user_role(message.from_user.id)
        return user_role == self.role