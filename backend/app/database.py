from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.pool import NullPool
from app.config.config import settings

engine = create_async_engine(url=settings.DATABASE_URL, poolclass=NullPool)

new_session = async_sessionmaker(bind=engine, expire_on_commit=False)

class Base(DeclarativeBase):
    pass

async def get_db():
    async with new_session() as session:
        yield session

async def setup_database():
    async with engine.connect() as conn:
        await conn.run_sync(Base.metadata.create_all)