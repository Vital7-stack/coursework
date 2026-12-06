import asyncio
import logging
import os

from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from dotenv import load_dotenv

# Загружаем переменные из .env
load_dotenv()


# Получаем токен из переменной окружения
TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')

if not TOKEN:
    raise ValueError("Ошибка: TELEGRAM_BOT_TOKEN не найден в файле .env!")

logging.basicConfig(level=logging.INFO)

bot = Bot(token=TOKEN)
dp = Dispatcher()


@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    """Отдаёт пользователю его chat_id — его нужно вписать в профиль."""
    chat_id = message.from_user.id

    await message.answer(
        f"Привет, {message.from_user.first_name}!\n"
        f"Твой chat_id: {chat_id}\n"
        f"Скопируй его и добавь в свой профиль на сайте — "
        f"после этого я буду слать тебе напоминания о привычках!"
    )


async def main():
    logging.info("Запуск бота...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
