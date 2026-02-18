from typing import Dict, Optional, Type
from telethon import events
from telethon.custom import Message
from app.constants.text_common import Messages
from app.infrastructure.telegram.bot_client import bot
from app.core.i18n import async_translate, _
from app.services.user_service import user_service
from app.bot.keyboards.commands import Commands
from app.bot.keyboards.base import KeyboardCallbackBase, KeyboardTextBase
from app.infrastructure.logging.logger import get_logger


logger = get_logger(__file__)


async def user_dashboard(event: Message):
    async with async_translate(user_id=event.sender_id):
        try:
            await user_service.delete_user_cache(telegram_user_id=event.sender_id)
            message = _("Hi, Welcome to this panel")
            buttons = None
                
            # Default to main dashboard if no specific panel is found, if key is button with type text, use _(button_text) to translate it, if key is class, use it to get buttons
            USER_PANELS: Dict[str, Dict[str, str | Type[KeyboardTextBase | KeyboardCallbackBase] | None]] = {
                Commands.CMD_START: {
                    "class": None,
                    "text": _(
                        "<b>👋 Welcome!</b>\n\n"
                        "Glad to see you here! This is your <i>Main Dashboard</i> 🚀.\n"
                        "From here, you can explore all the features, manage your settings, "
                        "and start your journey with us. ✨\n\n"
                        "Use the buttons below to navigate and get started!"
                    ),
                }
            }
            
            command = event.message.message
            if panel_info := USER_PANELS.get(command):
                panel_class: Optional[Type[KeyboardTextBase | KeyboardCallbackBase]] = panel_info.get("class")
                text: Optional[str] = panel_info.get("text")
                message: str = text if text else message
                buttons = panel_class.buttons() if panel_class else buttons
                
                
        except Exception as e:
            await user_service.delete_user_cache(telegram_user_id=event.sender_id)
            message = _(Messages.ERROR_IN_PROCESSING)
            buttons = None
            logger.error("Error in user dashboard.", exc_info=e)
        finally:
            await bot.send_message(
                entity=event.chat_id,
                message=message,
                buttons=buttons,
            )
            raise events.StopPropagation  
        
