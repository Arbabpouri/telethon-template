import abc
from sqlalchemy import select
from app.models.user.sql import UserSqlModel
from app.repositories.base import RepoBase, SqlRepoBase, MongoRepoBase
from app.models.user.base import UserModelDomain
from app.infrastructure.db.sqlalchemy import get_session

class UserRepoBase(abc.ABC):
    
    domain = UserModelDomain
    
    @abc.abstractmethod
    async def get_by_telegram_id(self, telegram_id: int) -> UserModelDomain | None:
        pass
    

class UserSqlRepo(SqlRepoBase[UserModelDomain, UserSqlModel], UserRepoBase):
    
    model = UserSqlModel
    
    def __init__(self):
        super().__init__()
        self.model = UserSqlModel
    
    async def get_by_telegram_id(self, telegram_id: int) -> UserModelDomain | None:
        async with get_session() as session:
            stmt = await select(self.model).where(UserSqlModel.telegram_id == telegram_id)
            result = await session.execute(statement=stmt)
            user = await result.one_or_none()
            
            if not user:
                return None
            
            user = user[0]
            user_domain = self.domain.model_validate(user)
            return user_domain
