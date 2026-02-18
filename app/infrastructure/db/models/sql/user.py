import shortuuid
from typing import List
from sqlalchemy import BigInteger, String, ForeignKey, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.infrastructure.db.sql import BaseModelSql
from app.core.settings import settings


class UserSqlModel(BaseModelSql):
    __tablename__ = "users"
    telegram_user_id: Mapped[int] = mapped_column(BigInteger, unique=True, nullable=False)
    balance: Mapped[int] = mapped_column(BigInteger, default=0, nullable=False)
    is_admin: Mapped[bool] = mapped_column(default=False, nullable=False)
    is_banned: Mapped[bool] = mapped_column(default=False, nullable=False)
    channels_joind: Mapped[List["ChannelMemberShipSqlModel"]] = relationship(back_populates="telegram_user")
    language: Mapped[str] = mapped_column(String(length=10), nullable=False, default=settings.default_lang)
    referral_code: Mapped[str] = mapped_column(String(10), unique=True, default=lambda: shortuuid.uuid(pad_length=10))
    referral_reward_given: Mapped[bool] = mapped_column(Boolean, nullable=True, default=None)
    referred_by_telegram_user_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("users.telegram_user_id"))
    referred_by: Mapped["UserSqlModel"] = relationship(
        "UserSqlModel", 
        back_populates="referrals", 
        remote_side=[telegram_user_id],
        foreign_keys=[referred_by_telegram_user_id]
    )
    referrals: Mapped[List["UserSqlModel"]] = relationship("UserSqlModel", back_populates="referred_by")


from app.infrastructure.db.models.sql.channel import ChannelMemberShipSqlModel
