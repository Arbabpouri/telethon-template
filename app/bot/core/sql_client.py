from typing import Type
from contextlib import asynccontextmanager
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from app.bot.core.settings import settings


_engine = create_async_engine(settings.sql_dsn, echo=False, future=True)


_AsyncSessionLocal: Type[AsyncSession] = sessionmaker(
    bind=_engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False
)


@asynccontextmanager
async def get_session():
    async with _AsyncSessionLocal() as session:
        try:
            yield session
            await session.commit()
        except:
            await session.rollback()
            raise

