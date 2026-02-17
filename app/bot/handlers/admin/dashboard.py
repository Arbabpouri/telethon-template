from typing import Dict, Type
from telethon import events
from telethon.custom import Message
from app.infrastructure.telegram.bot_client import bot
from app.core.i18n import async_translate, _
from app.bot.keyboards.commands import Commands
from app.bot.keyboards import admin_panel as admin_panel_keyboards
from app.bot.keyboards.base import KeyboardCallbackBase, KeyboardTextBase
from app.infrastructure.logging.logger import get_logger
from app.services.user_service import user_service
from app.services.channel_service import channel_service
from app.constants.text_common import Messages

logger = get_logger(__file__)


ADMIN_PANELS: Dict[str, Dict[str, str | Type[KeyboardTextBase | KeyboardCallbackBase] | None]] = {
    Commands.CMD_START: {
        "class": admin_panel_keyboards.AdminPanel,
        "text": (
            "<b>👋 Welcome Admin!</b>\n\n"
            "This is your <i>Main Dashboard</i>.\n"
            "Manage your channels, users, and broadcast messages all from here. 🚀"
        ),
    },
    admin_panel_keyboards.AdminPanel.Texts.ADMIN_MANAGEMENT: {
        "class": admin_panel_keyboards.AdminManagment,
        "text": (
            "<b>🛠 Admin Management Panel</b>\n\n"
            "Here you can add or remove admins, and control access permissions. 🔑"
        ),
    },
    admin_panel_keyboards.AdminPanel.Texts.USER_MANAGEMENT: {
        "class": admin_panel_keyboards.UserManagment,
        "text": (
            "<b>👥 User Management Panel</b>\n\n"
            "View, manage, or block users. Keep your community safe and organized. ✅"
        ),
    },
    admin_panel_keyboards.AdminPanel.Texts.BROADCAST_MESSAGE_PANEL: {
        "class": admin_panel_keyboards.BroadcastMessagePanel,
        "text": (
            "<b>📢 Broadcast Panel</b>\n\n"
            "Send messages to all users or target groups. Reach your audience instantly! ✉️"
        ),
    },
    admin_panel_keyboards.AdminPanel.Texts.CHANNEL_MANAGEMENT: {
        "class": admin_panel_keyboards.ChannelManagment,
        "text": (
            "<b>📺 Channel Management Panel</b>\n\n"
            "Manage channels, posts, and permissions. Keep your content organized. 📝"
        ),
    },
}


async def admin_dashboard(event: Message) -> None:
    async with async_translate(user_id=event.sender_id):
        try:
            message = "Default Text"
            buttons = None
            
            await user_service.delete_user_cache(telegram_user_id=event.sender_id)
            command = event.message.message
            panel_info = ADMIN_PANELS.get(command)
            
            if not panel_info:
                message = _(Messages.INVALID_COMMAND)
                buttons = admin_panel_keyboards.AdminPanel.buttons()
                return
            
            panel_class: Type[KeyboardTextBase | KeyboardCallbackBase] | None = panel_info("class")
                
            text: str | None = panel_info.get("text")
            
            message: str = _(text) if text else message

            if isinstance(panel_class, admin_panel_keyboards.ChannelManagment):
                channels = await channel_service.get_all_channels()
                channels = [channel async for channel in channels]
                buttons = panel_class.buttons(channels=channels)
            else:
                buttons = panel_class.buttons() if panel_class else buttons
                    
        except Exception as e:
            await user_service.delete_user_cache(telegram_user_id=event.sender_id)
            logger.error("Error in asmin dashboard.", exc_info=e)
            message = _(Messages.ERROR_IN_PROCESSING)
            buttons = admin_panel_keyboards.AdminPanel.buttons()
        finally:
            await bot.send_message(
                entity=event.chat_id,
                message=message,
                buttons=buttons
            )
            raise events.StopPropagation  
