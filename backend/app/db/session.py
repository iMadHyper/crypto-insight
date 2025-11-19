from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, declarative_base
from collections.abc import AsyncGenerator

from fastapi import Depends

from typing import Annotated

import os


ASYNC_DB_URL = os.getenv('ASYNC_DB_URL')

# create async engine
engine = create_async_engine(ASYNC_DB_URL, echo=True)

# create session fabric
AsyncSessionLocal = sessionmaker(bind=engine, expire_on_commit=False, class_=AsyncSession)

# base class for models
Base = declarative_base()


def get_sessionmaker():
    engine = create_async_engine(ASYNC_DB_URL, echo=True)
    return sessionmaker(bind=engine, expire_on_commit=False, class_=AsyncSession)

# Async session generator
async def get_async_session() -> AsyncGenerator[AsyncSession, None]:
    async with AsyncSessionLocal() as session:
        yield session

# Async session Dependency
AsyncSessionDep = Annotated[AsyncSession, Depends(get_async_session)]