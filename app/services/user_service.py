from typing import Optional, AsyncGenerator
from app.repositories.db.user_repo import UserSqlRepo
from app.repositories.fsm.user_cach_repo import UserCacheRepo
from app.schemas.user import UserCacheDomain
from app.schemas.user import UserModelDomain

class _UserService:
    
    def __init__(self, db_repo: UserSqlRepo = UserSqlRepo):  # TODO: add UserMongoRepo later
        self.__db_repo = db_repo
        self.__cache_repo = UserCacheRepo()
        
    async def is_admin(self, telegram_user_id: int) -> bool:
        user = await self.get_user(telegram_user_id=telegram_user_id)
        return user.is_admin if user else False
    
    async def is_banned(self, telegram_user_id: int) -> bool:
        user = await self.get_user(telegram_user_id=telegram_user_id)
        return user.is_banned if user else False
    
    async def get_user(self, telegram_user_id: int) -> UserModelDomain | None:
        user = await self.__db_repo.get_by_telegram_user_id(telegram_user_id=telegram_user_id)
        return user
    
    async def update_users_balance(self, amount: int) -> AsyncGenerator[UserModelDomain, None]:
        return await self.__db_repo.update_users_balance(amount=int(amount))

    async def get_all_telegram_user_ids(self) -> AsyncGenerator[int, None]:
        return await self.__db_repo.get_all_telegram_user_ids()
    
    async def get_admins(self) -> AsyncGenerator[UserModelDomain, None]: # type: ignore
        return await self.__db_repo.get_admins()
    
    async def add_user(
        self, 
        telegram_user_id: int, 
        balance: Optional[int] = 0, 
        is_admin: Optional[bool] = False,
        is_banned: Optional[bool] = False,
        referred_by: Optional[int] = None,
        referral_reward_given: Optional[bool] = None,
    ) -> UserModelDomain | None:

        user = await self.get_user(telegram_user_id=telegram_user_id)
        if not user:
            user_domain = UserModelDomain(
                telegram_user_id=telegram_user_id,
                balance=balance,
                is_admin=is_admin,
                is_banned=is_banned,
                referred_by=referred_by,
                referral_reward_given=referral_reward_given,
            )
            user = self.__db_repo.create(obj=user_domain)
        
        return user
        
    async def update_user(
        self,
        telegram_user_id: int,
        balance: Optional[int] = None,
        is_admin: Optional[bool] = None,
        is_banned: Optional[bool] = None,
    ) -> UserModelDomain | None:
        
        existing_user  = await self.get_user(telegram_user_id=telegram_user_id)
        
        if not existing_user :
            return None
        
        user_domain = UserModelDomain(
            telegram_user_id=telegram_user_id,
            balance=existing_user.balance if balance is None else balance,
            is_admin=existing_user.is_admin if is_admin is None else is_admin,
            is_banned=existing_user.is_banned if is_banned is None else is_banned,
        )
        
        update_user_data = await self.__db_repo.update(user_domain)
        return update_user_data
        
    async def delete_user(self, telegram_user_id: int) -> bool:
        existing_user = await self.get_user(telegram_user_id=telegram_user_id)
        if not existing_user:
            return False
        return await self.__db_repo.delete(existing_user)

    async def get_user_cache(self, telegram_user_id: int) -> UserCacheDomain | None:
        return await self.__cache_repo.get(identifier=int(telegram_user_id))
        
    async def set_user_cache(self, telegram_user_id: int, state: int, target: int | str | None = None) -> UserCacheDomain | None:
        data = UserCacheDomain(
            state=int(state),
            target=target,
        )
        return await self.__cache_repo.set(identifier=int(telegram_user_id), obj=data)
    
    async def delete_user_cache(self, telegram_user_id: int) -> bool:
        await self.__cache_repo.delete(identifier=int(telegram_user_id))


user_service = _UserService()
