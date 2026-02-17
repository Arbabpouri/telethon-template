from typing import List
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.types import BigInteger, String
from app.infrastructure.db.sql import BaseModelSql
from app.core.settings import settings


class UserSqlModel(BaseModelSql):
    __tablename__ = "users"
    telegram_user_id: Mapped[int] = mapped_column(BigInteger(), unique=True, nullable=False)
    balance: Mapped[int] = mapped_column(BigInteger(), default=0, nullable=False)
    is_admin: Mapped[bool] = mapped_column(default=False, nullable=False)
    is_banned: Mapped[bool] = mapped_column(default=False, nullable=False)
    channels_joind: Mapped[List["ChannelMemberShipSqlModel"]] = relationship(back_populates="telegram_user")
    language: Mapped[str] = mapped_column(String(length=10), nullable=False, default=settings.default_lang)


from app.infrastructure.db.models.sql.channel import ChannelMemberShipSqlModel
