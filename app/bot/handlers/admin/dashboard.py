from telethon import events
from telethon.custom import Message
from app.bot.core.bot_client import bot
from app.bot.core.i18n import async_translate, _


@bot.on(event=events.NewMessage())
async def cmd_admin(event: Message):
    async with async_translate(user_id=event.sender_id):
        await event.respond(
            _("WELCOME_TO_ADMIN_DASHBOARD"),
            buttons=None
        )
