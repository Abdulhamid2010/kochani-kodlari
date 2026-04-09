from aiogram import Bot, Dispatcher
from config import config
from database.db import Database

bot = Bot(token=config["BOT_TOKEN"])
dp = Dispatcher()

db = Database()