import asyncio
import os
import sys

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo

TOKEN = os.environ.get("BOT_TOKEN")
WEBAPP_URL = os.environ.get("WEBAPP_URL", "https://d24889137-crypto.github.io/goldiRoze/")

dp = Dispatcher()


@dp.message(CommandStart())
async def start(message: Message):
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="Открыть",
                    web_app=WebAppInfo(url=WEBAPP_URL)
                )
            ]
        ]
    )

    await message.answer(
        "Для тебя 🌹",
        reply_markup=keyboard
    )


async def main():
    if not TOKEN:
        sys.exit("Не задана переменная BOT_TOKEN")
    await dp.start_polling(Bot(token=TOKEN))


if __name__ == "__main__":
    asyncio.run(main())
