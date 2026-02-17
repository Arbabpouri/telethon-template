from app.schemas.base import DomainBase


class UserModelDomain(DomainBase):
    telegram_user_id: int
    balance: int
    is_admin: bool
    is_banned: bool
    language: str


class UserCacheDomain(DomainBase):
    state: int
    target: int | str | None = None
