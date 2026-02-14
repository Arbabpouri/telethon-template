from telethon import TelegramClient
from app.core.settings import settings


bot = TelegramClient(
    session=settings.session_path,
    api_id=settings.api_id,
    api_hash=settings.api_hash.get_secret_value(),
)
bot.parse_mode = "html"
