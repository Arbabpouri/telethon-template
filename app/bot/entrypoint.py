from telethon import TelegramClient
from app.core.settings import settings
from app.infrastructure.telegram.bot_client import bot
from app.bot.handlers.register_handlers import register_all_handlers


def main() -> None:
    
    register_all_handlers()
    
    client: TelegramClient = bot.start(bot_token=settings.bot_token.get_secret_value())
    client.run_until_disconnected()
    
    
if __name__ == "__main__":
    main()
