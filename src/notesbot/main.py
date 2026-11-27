from aiogram import Bot, Dispatcher
import asyncio
from aiogram.client.session.aiohttp import AiohttpSession
from notesbot.config import settings
import logging as log
from logging.handlers import RotatingFileHandler
from notesbot.handlers.handlers import router
from notesbot.errors import root
from notesbot.db.db import DataBaseApi


async def main():
    session = AiohttpSession(proxy=settings.proxy) if settings.proxy else None
    bot = Bot(token=settings.bot, session=session)
    dp = Dispatcher()

    # TODO: пофиксить логгирование
    log.basicConfig(
        level=log.INFO,
        format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        handlers=[
            log.StreamHandler(),
            RotatingFileHandler("logs/bot.log", maxBytes=5_000_000, backupCount=3, encoding="utf-8")
        ]
    )

    root.include_routers(router)
    dp.include_router(root)


    async with DataBaseApi(url=settings.db_url) as api:
        await api.init_db()
        await dp.start_polling(bot, api=api)


if __name__ == "__main__":
    asyncio.run(main())