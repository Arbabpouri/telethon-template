import asyncio
import nest_asyncio
from telethon import events
from pydantic import BaseModel
from typing import Optional, Callable, Tuple
from app.services.user_service import user_service
from app.core.i18n import async_translate, _

nest_asyncio.apply()

def set_filter(
    event,
    is_private: Optional[bool] = True,
    is_group: Optional[bool] = False,
    is_channel: Optional[bool] = False,
    is_admin: Optional[bool] = False,
    is_banned: Optional[bool] = False,
    buttons_texts: Optional[list[str] | str] = None,
    in_states: Optional[list[int] | int] = None,
    data_parsers: Optional[list[Callable] | Callable] = None,
    actions: Optional[list[str]] = None,
) -> bool:
    
    async def async_inner():
        
        user_id: int = event.user_id if isinstance(events.ChatAction) else event.sender_id
    
        if is_private is not None and event.is_private is not is_private:
            return False
        elif is_group is not None and event.is_group is not is_group:
            return False
        elif is_channel is not None and event.is_channel is not is_channel:
            return False
        elif is_admin is not None and is_admin is not await user_service.is_admin(telegram_user_id=user_id):
            return False
        elif is_banned is not None and is_banned is not await user_service.is_banned(telegram_user_id=user_id):
            return False
        elif buttons_texts is not None:
            
            if not isinstance(event, events.NewMessage):
                return False
            
            text: str = str(event.message.message)
            
            if not text:
                return False
            
            if isinstance(buttons_texts, str):
                buttons_texts = [buttons_texts]
            
            async with async_translate(user_id=event.sender_id):
                translated_buttons_texts = [_(button_text) for button_text in buttons_texts]
            if text not in translated_buttons_texts:
                return False
        
        elif in_states is not None:
            
            if isinstance(in_states, int):
                in_states = [in_states]
            
            state = await user_service.get_state(telegram_user_id=user_id)
            if state not in in_states:
                return False
        
        elif data_parsers is not None:
            
            if not isinstance(event, events.CallbackQuery.Event):
                return False
            
            if isinstance(data_parsers, Callable):
                data_parsers = [data_parsers]
                
            if isinstance(actions, str):
                actions = [actions]
            
            for parser in data_parsers:
                
                parsed: Tuple[str, Optional[BaseModel]] | None = parser()
                
                if not parsed:
                    continue
                
                action, _ = parsed
                
                if actions is not None:
                    if action not in actions:
                        continue
                
                break
            
            else:
                return False
                
        return True
    
    loop = asyncio.get_event_loop()
    return loop.run_until_complete(async_inner())
