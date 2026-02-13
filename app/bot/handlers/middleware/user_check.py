from telethon import events
from telethon.custom import Message
from app.infrastructure.telegram.bot_client import bot
from app.core.i18n import async_translate, _
from app.bot.utils.filter import set_filter


async def ensure_user_in_db_message(event: Message) -> None:
    pass


async def ensure_user_in_db_callback(event: events.CallbackQuery.Event) -> None:
    pass
