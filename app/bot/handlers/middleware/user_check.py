from telethon import events
from telethon.custom import Message
from app.infrastructure.telegram.bot_client import bot
from app.services.user_service import user_service
from app.services.channel_service import channel_service
from app.services.channel_membership_service import channel_membership_service
from app.core.i18n import async_translate, _
from app.bot.utils.filter import set_filter


async def ensure_user_in_db(event: Message | events.CallbackQuery.Event) -> None:
    
    if not await user_service.get_user(telegram_user_id=event.sender_id):
        await user_service.add_user(telegram_user_id=event.sender_id)
    
    channels = await channel_service.get_all_channels()
    channel_ids = [channel.telegram_channel_id for channel in channels]

    if await channel_membership_service.check_memberships(telegram_user_id=event.sender_id, telegram_channel_id=channel_ids):
        channels_buttons = None
        await bot.send_message(
            entity=event.chat_id,
            message = _("⚠ You must join the following channels to access this bot."),
            buttons=channels_buttons,
        )
        raise events.StopPropagation
