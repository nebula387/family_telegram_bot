import asyncio
import logging
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message
from aiogram.filters import CommandStart

from config import TELEGRAM_TOKEN, BOT_NAMES
from llm import ask
from search import should_search, search

logging.basicConfig(level=logging.INFO)
bot = Bot(token=TELEGRAM_TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start(message: Message):
    await message.reply("Привет! Я умный ассистент Буся 🤖 Спрашивайте что угодно!")

@dp.message(F.text)
async def handle_message(message: Message):
    user_text = message.text or ""

    if message.chat.type in ["group", "supergroup"]:
        bot_info = await bot.get_me()
        text_lower = user_text.lower()

        is_reply_to_bot = (message.reply_to_message and
                           message.reply_to_message.from_user.id == bot_info.id)
        is_mentioned = f"@{bot_info.username}".lower() in text_lower
        is_called_by_name = any(name in text_lower for name in BOT_NAMES)

        if not is_reply_to_bot and not is_mentioned and not is_called_by_name:
            return  # игнорируем сообщение

        # Убираем обращение из текста
        for name in BOT_NAMES:
            user_text = user_text.lower().replace(name, "").strip()

    await bot.send_chat_action(message.chat.id, "typing")

    search_results = None
    if should_search(user_text):
        await message.reply("🔍 Ищу в интернете...")
        search_results = search(user_text)

    response = ask(user_text, search_results)
    await message.reply(response)

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())