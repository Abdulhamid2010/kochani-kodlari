import asyncio
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
from config import config
from database.db import Database
from handlers.register import router as register_router  
from handlers.start import router as start_router
from handlers.user.profile import router as profile_router
from handlers.product import router as product_router
from handlers.user.order import router as orders_router
from handlers.admin.adminn import router as admin_router
from handlers.admin.productt import router as admin_product_router
from handlers.admin.broadcast import router as broadcast_router


async def main():
    bot = Bot(token=config["BOT_TOKEN"])
    dp = Dispatcher(storage=MemoryStorage())
    db = Database()
    await db.connection()
    bot.db = db  
    dp.include_router(register_router)   
    dp.include_router(start_router)

    dp.include_router(profile_router)
    dp.include_router(product_router)
    dp.include_router(orders_router)

    dp.include_router(admin_router)
    dp.include_router(admin_product_router)
    dp.include_router(broadcast_router)

    print("Bot ishga tushdi ")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())