import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.exceptions import TelegramNetworkError

from config import BOT_TOKEN
from db.db import init_db
from handlers.student import router as student_router
from handlers.teacher import router as teacher_router

logging.basicConfig(level=logging.INFO)

async def main():
    if not BOT_TOKEN:
        raise SystemExit("BOT_TOKEN topilmadi. .env faylga BOT_TOKEN yozing.")

    await init_db()

    bot = Bot(token=BOT_TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    dp = Dispatcher(storage=MemoryStorage())
    dp.include_router(teacher_router)
    dp.include_router(student_router)

    try:
        await bot.delete_webhook(drop_pending_updates=True)
        await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())
    except TelegramNetworkError as e:
        logging.error("Telegram network error: %s", e)
        raise
    finally:
        await bot.session.close()

if __name__ == "__main__":
    asyncio.run(main())
