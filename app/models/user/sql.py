from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.types import BigInteger
from app.bot.models.sql.base import BaseModelSql


class UserSqlModel(BaseModelSql):
    __tablename__ = "users"
    user_id: Mapped[int] = mapped_column(BigInteger(), unique=True)
    balance: Mapped[int] = mapped_column(BigInteger(), default=0)
    is_admin: Mapped[bool] = mapped_column(default=False)
    is_banned: Mapped[bool] = mapped_column(default=False)
