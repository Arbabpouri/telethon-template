from typing import final
from app.infrastructure.cache.redis import redis_client


class CachBaseRepo[TDomain]:

    def __init__(self):
        pass
    
    
    @final
    @property
    async def client(self):
        return redis_client
    
    async def get(self, **kwords) -> TDomain:
        pass
    
    async def set(self, obj: TDomain) -> TDomain | None:
        pass
    
    async def remove(self, obj: TDomain) -> bool:
        pass
    