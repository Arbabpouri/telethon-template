from telethon import types
from telethon import errors
from telethon import events
from telethon import functions
from telethon.custom import Message
from app.infrastructure.telegram.bot_client import bot
from app.services.user_service import user_service
from app.services.channel_service import channel_service
from app.services.channel_membership_service import channel_membership_service
from app.core.i18n import async_translate, _
from app.bot.keyboards.user_panel import ChannelMembership


async def ensure_user_in_db(event: Message | events.CallbackQuery.Event) -> None:
    
    check_memberships_from_telegram = False
    user_exist = await user_service.get_user(telegram_user_id=event.sender_id)
    if not user_exist:
        user_exist = await user_service.add_user(telegram_user_id=event.sender_id)
        check_memberships_from_telegram = True
    
    channels = await channel_service.get_all_channels()
    channels = [channel async for channel in channels]
    channel_ids = [channel.telegram_channel_id for channel in channels]
    
    channel_to_subscribe = []

    if check_memberships_from_telegram:
        for channel_id in channel_ids:
            try:
                await bot(
                    functions.channels.GetParticipantRequest(
                        channel=types.PeerChannel(int(channel_id)),
                        participant=types.PeerUser(event.sender_id),
                    )
                )
            except errors.UserNotParticipantError:
                channel_to_subscribe.append(channel)
            except (errors.ChatAdminRequiredError, errors.ChannelPrivateError):
                await channel_service.delete_channel(telegram_channel_id=channel_id)
            except Exception:
                pass

    else:
        check_memberships = await channel_membership_service.check_memberships(
            telegram_user_id=event.sender_id,
            telegram_channel_id=channel_ids,
        )
        
        if check_memberships:
            for channel in channels:
                
                if len(channel_to_subscribe) >= len(check_memberships):
                    break
                elif channel.telegram_channel_id in check_memberships:
                    channel_to_subscribe.append(channel)

    if channel_to_subscribe:
        async with async_translate(language=user_exist.language):
            buttons = ChannelMembership.buttons(channels=channel_to_subscribe)
            await bot.send_message(
                entity=event.chat_id,
                message=_("⚠ To use the robot's services, you must first become a member of the following channels."),
                buttons=buttons,
            )
        
        raise events.StopPropagation
