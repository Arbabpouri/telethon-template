from app.bot.repositories.user_repo import UserRepoSql

class UserServiceDB:
    
    def __init__(self, db_repo: UserRepoSql):
        self.db_repo = db_repo
        
    async def is_admin(self, user_id: int) -> bool:
        return await self.db_repo.is_admin(user_id=int(user_id))
    
    
        