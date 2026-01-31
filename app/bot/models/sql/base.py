from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.types import BigInteger

class BaseModelSql(DeclarativeBase):
    id = Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
