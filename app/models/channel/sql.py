from typing import List
from datetime import datetime, timezone
from sqlalchemy import BigInteger, String, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func
from app.infrastructure.db.sqlalchemy import BaseModelSql
from app.models.user.sql import UserSqlModel


class ChannelSqlModel(BaseModelSql):

    __tablename__ = "channels_locked"
    telegram_channel_id: Mapped[int] = mapped_column(BigInteger(), unique=True, nullable=False, index=True)
    channel_name: Mapped[str] = mapped_column(String(length=300))
    channel_url: Mapped[str] = mapped_column(String(length=300))
    created_time: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), 
        nullable=False, 
        default=lambda: datetime.now(timezone.utc), 
        server_default=func.now()
    )
    members_in_channel: Mapped[List["ChannelMemberShipSqlModel"]] = relationship(back_populates="telegram_group")


class ChannelMemberShipSqlModel(BaseModelSql):
    __tablename__ = "channel_memberships"
    telegram_user_id: Mapped[int] = ForeignKey("users.telegram_user_id")
    telegram_user: Mapped["UserSqlModel"] = relationship(back_populates="channels_joind")
    telegram_channel_id: Mapped[int] = ForeignKey()
    telegram_channel: Mapped["ChannelSqlModel"] = relationship(back_populates="members_in_channel")
