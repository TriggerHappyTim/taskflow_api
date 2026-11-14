from collections.abc import AsyncGenerator

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from app.core.config import settings

engine = create_async_engine(settings.DATABASE_URL, echo=False)
AsyncSessionLocal = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,
)


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()

"""
Что тут происходит:
engine — это "менеджер подключений". Он не подключается сразу, а создаёт пул соединений по мере необходимости.
AsyncSessionLocal — фабрика, которая создаёт сессии. Одна сессия = одна "транзакция" (набор операций с БД).
get_db — это Dependency Injection (внедрение зависимости). FastAPI автоматически вызовет эту функцию перед каждым запросом и передаст сессию в роутер.
"""