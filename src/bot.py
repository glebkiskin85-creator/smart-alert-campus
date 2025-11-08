import asyncio
import os
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message
from dotenv import load_dotenv
from analyzer import analyze_url
from database import init_db, save_check

# Загружаем токен из .env
load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

# Проверка токена
if not BOT_TOKEN:
    raise ValueError("❌ Ошибка: токен не найден! Добавь BOT_TOKEN в .env")

# Инициализация бота и диспетчера
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


# --- ОБРАБОТЧИКИ ---

@dp.message(Command("start"))
async def start(message: Message):
    """Приветственное сообщение"""
    await message.answer(
        "👋 Привет! Я бот *Smart Alert Campus*.\n"
        "Отправь мне ссылку, и я проверю, безопасна ли она 🔍",
        parse_mode="Markdown"
    )


@dp.message(F.text)
async def analyze(message: Message):
    """Проверка ссылки"""
    text = message.text.strip()
    result = analyze_url(text)

    # Сохраняем в базу
    save_check(message.from_user.id, text, result)

    # Отправляем ответ пользователю
    await message.answer(result)


# --- ЗАПУСК ---

async def main():
    print("✅ Smart Alert Campus запущен и готов к работе...")
    init_db()  # создаем базу при запуске
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
