from typing import Optional
from sqlalchemy import select
from app.bot.core.sql_client import get_session
from app.bot.models.sql.user import UserSqlModel


class UserRepoSql:

    def __init__(self):
        pass


    async def is_admin(self, user_id: int) -> bool:

        async with get_session() as session:
            stmt = select(UserSqlModel).where(UserSqlModel.user_id == int(user_id)).where(UserSqlModel.is_admin.is_(True))
            result = await session.execute(stmt)
            user: Optional[UserSqlModel] = await result.scalar_one_or_none()
            return bool(user)
    
    async def is_banned(self, user_id: int) -> bool:

        async with get_session() as session:
            stmt = select(UserSqlModel).where(UserSqlModel.user_id == int(user_id)).where(UserSqlModel.is_banned.is_(True))
            result = await session.execute(stmt)
            user: Optional[UserSqlModel] = await result.scalar_one_or_none()
            return bool(user)

