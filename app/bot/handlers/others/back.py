from typing import Dict, Optional, Type
from telethon import events
from telethon.custom import Message
from app.constants.text_common import Messages
from app.infrastructure.telegram.bot_client import bot
from app.core.i18n import async_translate, _
from app.services.user_service import user_service
from app.bot.keyboards import admin_panel as admin_panel_keyboards
from app.bot.keyboards.base import KeyboardCallbackBase, KeyboardTextBase
from app.infrastructure.logging.logger import get_logger


logger = get_logger(__file__)


async def back_handlers(event: Message):
    async with async_translate(user_id=event.sender_id):
        try:
            await user_service.delete_user_cache(telegram_user_id=event.sender_id)
        
            message = _("Hi, Welcome to this panel")
            buttons = None
            
            # Define a mapping of commands to their corresponding panel classes and texts, use _() for translation
            BACKS: Dict[str, Dict[str, str | Type[KeyboardTextBase | KeyboardCallbackBase] | None]] = {
                _(admin_panel_keyboards.BackToAdminManagment.Texts.BACK_TO_ADMIN_MANAGMENT): {
                    "class": admin_panel_keyboards.AdminManagment,
                    "text": _(
                        "<b>🔙 Back to Admin Management</b>\n\n"
                        "You are now back in the Admin Management panel. Manage your admins and permissions here."
                    ),
                },
                _(admin_panel_keyboards.BackToBroadcastPanel.Texts.BACK_TO_BROADCAST_PANEL): {
                    "class": admin_panel_keyboards.BroadcastMessagePanel,
                    "text": _(
                        "<b>📢 Back to Broadcast Panel</b>\n\n"
                        "You are now back in the Broadcast Message panel. Send messages to your users here."
                    ),
                },
                _(admin_panel_keyboards.BackToChannelManagment.Texts.BACK_TO_CHANNEL_MANAGMENT): {
                    "class": admin_panel_keyboards.ChannelManagment,
                    "text": _(
                        "<b>📺 Back to Channel Management</b>\n\n"
                        "You are now back in the Channel Management panel. Manage your channels and posts here."
                    ),
                },
                _(admin_panel_keyboards.BackToUserManagment.Texts.BACK_TO_USER_MANAGMENT): {
                    "class": admin_panel_keyboards.UserManagment,
                    "text": _(
                        "<b>👥 Back to User Management</b>\n\n"
                        "You are now back in the User Management panel. View and manage your users here."
                    ),
                },
            }
            
            command = event.message.message
            if panel_info := BACKS.get(command):
                
                panel_class: Optional[Type[KeyboardTextBase | KeyboardCallbackBase]] = panel_info.get("class")
                text: Optional[str] = panel_info.get("text")
                
                message: str = text if text else message
                buttons = panel_class.buttons() if panel_class else buttons
                
        except Exception as e:
            await user_service.delete_user_cache(telegram_user_id=event.sender_id)
            message = _(Messages.ERROR_IN_PROCESSING)
            buttons = None
            logger.error("Error in back handlers.", exc_info=e)
        finally:
            await bot.send_message(
                entity=event.chat_id,
                message=message,
                buttons=buttons,
            )
            raise events.StopPropagation  
        
