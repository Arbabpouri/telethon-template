import abc
from typing import Optional, AsyncGenerator, final
from sqlalchemy import select, update, delete
from sqlalchemy.ext.asyncio import AsyncSession
from app.infrastructure.db.sqlalchemy import get_session
from app.infrastructure.db.sqlalchemy import BaseModelSql
from app.models.base import DomainBase


class RepoBase[TDomain, TModelOrDoc](abc.ABC):
    
    @abc.abstractmethod
    def __init__(self):
        self.domain: Optional[type[DomainBase]] = None
        self.model: Optional[type[BaseModelSql]] = None # TODO: add MongoModel later to the Union
    
    @abc.abstractmethod
    def __get_conn(self):
        pass
    
    @abc.abstractmethod
    async def get_all(self) -> AsyncGenerator[TDomain, None]:
        pass
    
    @abc.abstractmethod
    async def get_by_id(self, id: int) -> TDomain | None:
        pass
    
    @abc.abstractmethod
    async def create(self, ob: TDomain) -> TDomain | None:
        pass
    
    @abc.abstractmethod
    async def update(self, obj: TDomain) -> TDomain | None:
        pass
    
    @abc.abstractmethod
    async def delete(self, obj: TDomain) -> bool:
        pass
        
    def __init_subclass__(cls):
        
        if cls.__name__.endswith("RepoBase"):
            return super().__init_subclass__()
        
        for base in cls.__orig_bases__:
            if (
                hasattr(base, "__args__") and 
                hasattr(cls, "model") and
                hasattr(cls, "domain") and
                cls.model and
                cls.domain and
                issubclass(cls.domain, DomainBase) and
                (
                    issubclass(cls.model, BaseModelSql) # TODO: add MongoModel check later
                )
            ):
                return super().__init_subclass__()
            else:
                raise TypeError(f"Class {cls.__name__} must inherit from 'BaseRepo' with a specific type T and define 'model' and 'domain' attributes.")
        
    
class SqlRepoBase[TDomain, TModelOrDoc](RepoBase[TDomain, TModelOrDoc]):
    
    def __init__(self):
        super().__init__()
    
    @final
    def __get_conn(self) -> AsyncSession:
        return get_session
    
    async def get_all(self) -> AsyncGenerator[TDomain, None]:
        async with self.__get_conn() as session:
            stmt = select(self.model)
            result = await session.execute(statement=stmt)
            items = await result.scalars().all()
            for item in items:
                yield self.domain.model_validate(item)
    
    async def get_by_id(self, id: int) -> TDomain | None:
        async with self.__get_conn() as session:
            stmt = select(self.model).where(self.model.id == id)
            result = await session.execute(statement=stmt)
            item = await result.one_or_none()
            if not item:
                return None
            item = item[0]
            item_domain = self.domain.model_validate(item)
            return item_domain
    
    async def create(self, obj: TDomain) -> TDomain | None:
        if not isinstance(obj, self.domain):
            return None
        async with self.__get_conn() as session:
            add_item = self.model(**obj.model_dump())
            session.add(add_item)
            await session.refresh(add_item)
            return obj
    
    async def update(self, obj: TDomain) -> TDomain | None:
        if not isinstance(obj, self.domain):
            return None
        async with self.__get_conn() as session:
            stmt = select(self.model).where(self.model.id == obj.id)
            result = await session.execute(statement=stmt)
            item = await result.one_or_none()
            if not item:
                return None
            item = item[0]

            columns = set(item.__table__.columns.keys())
            model_field = set(obj.__annotations__.keys())
            
            common_fields = columns.intersection(model_field)
            
            if not common_fields:
                return None
            
            update_data = {k: getattr(obj, k) for k in common_fields}
            if not update_data:
                return None
            
            stmt = update(self.model).where(self.model.id == obj.id).values(**update_data)
            await session.execute(statement=stmt)
            await session.refresh(item)
            return obj

    async def delete(self, obj: TDomain) -> bool:
        if not isinstance(obj, self.domain):
            return False
        async with self.__get_conn() as session:
            stmt = delete(self.model).where(self.model.id == obj.id)
            delete_item = await session.execute(statement=stmt)
            if delete_item.rowcount == 0:
                return False
            
            return True


class MongoRepoBase[TDomain, TModelOrDoc](RepoBase[TDomain, TModelOrDoc]):
    
    def __init__(self):
        super().__init__()
        
    @final
    def __get_conn(self):
        pass
    
    async def get_all(self) -> list[TDomain]:
        pass
    
    async def get_by_id(self, id: int) -> TDomain | None:
        pass
    
    async def create(self, obj: TDomain) -> TDomain | None:
        pass
    
    async def update(self, obj: TDomain) -> TDomain | None:
        pass
    
    async def delete(self, obj: TDomain) -> bool:
        pass
