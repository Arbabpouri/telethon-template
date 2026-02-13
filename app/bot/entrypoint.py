import asyncio
from telethon import TelegramClient
from app.core.settings import settings
from app.infrastructure.telegram.bot_client import bot
from app.bot.handlers.register_handlers import register_all_handlers


async def main() -> None:
    
    register_all_handlers()
    
    bot: TelegramClient = bot.start(bot_token=settings.bot_token.get_secret_value())
    bot.run_until_disconnected()
    
    
if __name__ == "__main__":
    loop = asyncio.get_event_loop()
    loop.run_until_complete(main())
