from typing import Dict, Type
from telethon import events
from telethon.custom import Message
from app.infrastructure.telegram.bot_client import bot
from app.core.i18n import async_translate, _
from app.services.user_service import user_service
from app.bot.keyboards.commands import Commands
from app.bot.keyboards.base import KeyboardCallbackBase, KeyboardTextBase
from app.infrastructure.logging.logger import get_logger

logger = get_logger(__file__)

USER_PANELS: Dict[str, Dict[str, str | Type[KeyboardTextBase | KeyboardCallbackBase] | None]] = {
    Commands.CMD_START: {
        "class": None,
        "text": (
            "<b>👋 Welcome!</b>\n\n"
            "Glad to see you here! This is your <i>Main Dashboard</i> 🚀.\n"
            "From here, you can explore all the features, manage your settings, "
            "and start your journey with us. ✨\n\n"
            "Use the buttons below to navigate and get started!"
        ),
    }
}

async def user_dashboard(event: Message):
    try:
        await user_service.delete_user_cache(telegram_user_id=event.sender_id)
        async with async_translate(user_id=event.sender_id):
            command = event.message.message
            if panel_info := USER_PANELS.get(command):
                panel_class: Type[KeyboardTextBase | KeyboardCallbackBase] | None = panel_info("class")
                text: str | None = panel_info.get("text")
                
                message_text: str = _(text) if text else _("Hi, Welcome to this panel")
                
                await bot.send_message(
                    entity=event.chat_id,
                    message=message_text,
                    buttons=panel_class.buttons() if panel_class else None
                )
    except Exception as e:
        logger.error("Error in asmin dashboard.", exc_info=e)
    finally:
        raise events.StopPropagation  
        
