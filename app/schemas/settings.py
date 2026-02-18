from app.schemas.base import DomainBase


class SettingsModelDomain(DomainBase):
    referral_bonus: int
    start_bonus: int
