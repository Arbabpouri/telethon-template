from typing import Optional
from datetime import datetime
from app.models.base import DomainBase
from app.models.user.base import UserModelDomain


class ChannelModelDomain(DomainBase):
    telegram_channel_id: int
    channel_name: str
    channel_url: str
    created_time: datetime


class ChannelMemberShipModelDomain(DomainBase):
    telegram_user_id: int
    telegram_user: Optional[UserModelDomain] = None
    telegram_channel_id: int
    telegram_channel: Optional[ChannelModelDomain] = None
