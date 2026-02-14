from telethon import events
from telethon.custom import Message
from app.infrastructure.telegram.bot_client import bot
from app.core.i18n import async_translate, _
from app.bot.utils.filter import set_filter


async def user_dashboard(event: Message):
    async with async_translate(user_id=event.sender_id):
        await event.respond(
            _("WELCOME_TO_START_DASHBOARD"),
            buttons=None
        )
