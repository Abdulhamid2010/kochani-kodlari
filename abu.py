import asyncio
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
from config import config   
from database.db import Database
from handlers.start import router as start_router
from handlers.register import router as register_router

bot = Bot(token=config["BOT_TOKEN"])  
storage = MemoryStorage()
dp = Dispatcher(storage=storage)
db = Database()

async def main():
    await db.connection()
    dp["db"] = db
    dp.include_router(start_router)
    dp.include_router(register_router)

    print("Bot ishga tushdi otib teshirur kocha")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())