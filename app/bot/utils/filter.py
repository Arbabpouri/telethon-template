from typing import Optional
from app.services.user_service import user_service


async def set_filter(
    event,
    chat_id: int,
    is_private: Optional[bool] = True,
    is_group: Optional[bool] = False,
    is_channel: Optional[bool] = False,
    is_admin: Optional[bool] = False,
    is_banned: Optional[bool] = False,
) -> bool:
    
    if is_private is not None and event.is_private is not is_private:
        return False
    elif is_group is not None and event.is_group is not is_group:
        return False
    elif is_channel is not None and event.is_channel is not is_channel:
        return False
    elif is_admin is not None and is_admin is not await user_service.is_admin(telegram_user_id=chat_id):
        return False
    elif is_banned is not None and is_banned is not await user_service.is_banned(telegram_user_id=chat_id):
        return False
    
    return True
    