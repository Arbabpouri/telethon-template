from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.types import BigInteger
from app.infrastructure.db.sqlalchemy import BaseModelSql
from app.models.user.base import UserModelDomain


class UserSqlModel(BaseModelSql):
    __tablename__ = "users"
    telegram_id: Mapped[int] = mapped_column(BigInteger(), unique=True, nullable=False)
    balance: Mapped[int] = mapped_column(BigInteger(), default=0, nullable=False)
    is_admin: Mapped[bool] = mapped_column(default=False, nullable=False)
    is_banned: Mapped[bool] = mapped_column(default=False, nullable=False)
