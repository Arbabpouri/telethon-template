from datetime import datetime
from app.models.base import DomainBase

class ChannelModelDomain(DomainBase):
    id: int | str | None = None
    telegram_channel_id: int
    channel_name: str
    channel_url: str
    created_time: datetime
    