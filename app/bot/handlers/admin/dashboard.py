from telethon import events
from telethon.custom import Message
from core.clients import bot

@bot.on(event=events.NewMessage())
async def cmd_admin(event: Message):
    await event.respond("Welcome to the admin dashboard!")