import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from config import load_config
from database.db import init_db
from handlers.admin import setup_admin_handlers
from handlers.start import setup_start_handlers


async def main() -> None:
    logging.basicConfig(level=logging.INFO)

    config = load_config()
    await init_db()

    bot = Bot(
        token=config.bot_token,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )

    dp = Dispatcher()

    dp.include_router(setup_start_handlers(config))
    dp.include_router(setup_admin_handlers(config))

    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())