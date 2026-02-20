from datetime import datetime
from typing import Optional, List
from app.schemas.base import DomainBase


class UserModelDomain(DomainBase):
    telegram_user_id: int
    balance: int
    is_admin: bool
    is_banned: bool
    channels_joind: Optional["ChannelMemberShipModelDomain"] = None
    language: str
    referral_code: Optional[str] = None
    referral_reward_given: Optional[bool] = None
    referred_by_telegram_user_id: Optional[int] = None
    referred_by: Optional["UserModelDomain"] = None
    referrals: Optional[List["UserModelDomain"]] = None
    created_datetime: Optional[datetime] = None
    last_datetime_membership_check: Optional[datetime] = None


class UserCacheDomain(DomainBase):
    state: int
    target: int | str | None = None

from app.schemas.channel import ChannelMemberShipModelDomain