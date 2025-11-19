import asyncio
from .session import engine, Base
from . import models


async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    print("✅ Все таблицы созданы!")
        
        

if __name__ == '__main__':
    asyncio.run(init_db())