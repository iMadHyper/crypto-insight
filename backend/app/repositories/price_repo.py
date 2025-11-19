from app.db.models import Price
from app.schemas.price import PriceCreate

from sqlalchemy import select, desc
from sqlalchemy.ext.asyncio import AsyncSession

from datetime import datetime


async def create_price(session: AsyncSession, data: PriceCreate) -> Price:
    price = Price(**data.model_dump())
    session.add(price)
    await session.commit()
    await session.refresh(price)
    return price


async def get_current_price(session: AsyncSession, crypto_id: str) -> Price | None:
    result = await session.execute(
        select(Price)
        .where(Price.crypto_id == crypto_id)
        .order_by(desc(Price.last_updated))
        .limit(1)
    )
    return result.scalar_one_or_none()


async def get_price_by_last_updated(session: AsyncSession, crypto_id: str, last_updated: datetime) -> Price | None:
    result = await session.execute(
        select(Price)
        .where(Price.crypto_id == crypto_id)
        .where(Price.last_updated == last_updated)
    )
    return result.scalar_one_or_none()