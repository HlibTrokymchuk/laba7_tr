import asyncio
import os
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")
dp = Dispatcher()

@dp.message(CommandStart())
async def start_handler(message: Message):
    await message.answer("Привіт! Я ехо-бот. Надішли повідомлення, і я повторю його.")

@dp.message()
async def echo_handler(message: Message):
    if message.text:
        await message.answer(message.text)
    else:
        await message.answer("Поки що я повторюю лише текстові повідомлення.")

async def main():
    if not TOKEN:
        raise RuntimeError("Не знайдено BOT_TOKEN. Створи .env на основі .env.example.")
    bot = Bot(token=TOKEN)
    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()

if __name__ == "__main__":
    asyncio.run(main())
