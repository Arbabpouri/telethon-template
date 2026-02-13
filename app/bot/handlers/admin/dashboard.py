from telethon import events
from telethon.custom import Message
from app.infrastructure.telegram.bot_client import bot
from app.core.i18n import async_translate, _
from app.bot.utils.filter import set_filter


@bot.on(event=events.NewMessage(incoming=True, func=lambda e: set_filter(event=e, chat_id=e.chat_id, is_admin=True)))
async def cmd_admin(event: Message):
    async with async_translate(user_id=event.sender_id):
        await event.respond(
            _("WELCOME_TO_ADMIN_DASHBOARD"),
            buttons=None
        )
