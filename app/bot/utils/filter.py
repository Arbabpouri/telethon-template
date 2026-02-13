from typing import Optional
from app.services.user_service import user_service


async def set_filter(
    event,
    chat_id: int,
    is_private: Optional[bool] = True,
    is_group: Optional[bool] = None,
    is_channel: Optional[bool] = None,
    is_admin: Optional[bool] = None,
    is_banned: Optional[bool] = None,
) -> bool:
    
    pass
    