from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os
from dotenv import load_dotenv

load_dotenv()

# Async URL for async SQLAlchemy / FastAPI
ASYNC_DATABASE_URL = os.getenv(
    "DATABASE_URL_ASYNC",
    "postgresql+asyncpg://postgres:devs123@localhost:5432/geodb"
)

# Sync URL for GeoPandas / blocking PostGIS inserts
SYNC_DATABASE_URL = os.getenv(
    "DATABASE_URL_SYNC",
    "postgresql+psycopg2://postgres:devs123@localhost:5432/geodb"
)

# Synchronous engine for GeoPandas
sync_engine = create_engine(SYNC_DATABASE_URL, echo=True)

# Async engine for FastAPI / normal queries
engine = create_async_engine(ASYNC_DATABASE_URL, echo=True)
AsyncSessionLocal = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)
Base = declarative_base()

# Async dependency for FastAPI
async def get_db():
    async with AsyncSessionLocal() as session:
        yield session
