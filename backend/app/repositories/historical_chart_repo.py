from app.db.models import HistoricalChart
from app.schemas.historical_chart import HistoricalChartCreate

from sqlalchemy import select, desc
from sqlalchemy.ext.asyncio import AsyncSession

from datetime import datetime


async def create_historical_charts(session: AsyncSession, data: list[HistoricalChartCreate]) -> list[HistoricalChart]:
    '''
    Creates many historical charts
    '''
    objs = [HistoricalChart(**item.model_dump()) for item in data]
    session.add_all(objs)
    await session.commit()
    return objs


async def get_crypto_historical_chart_by_timestamp(session: AsyncSession, crypto_id: str, timestamp: datetime) -> HistoricalChart | None:
    '''
    Returns crypto historical chart data by timestamp
    '''
    result = await session.execute(
        select(HistoricalChart)
        .where(HistoricalChart.crypto_id == crypto_id, HistoricalChart.timestamp == timestamp)
    )
    return result.scalar_one_or_none()


async def get_crypto_historical_charts(session: AsyncSession, crypto_id: str) -> list[HistoricalChart]:
    '''
    Returns all crypto historical chart data
    '''
    result = await session.execute(
        select(HistoricalChart)
        .where(HistoricalChart.crypto_id == crypto_id)
        .order_by(desc(HistoricalChart.timestamp))
    )
    charts: list[HistoricalChart] | None = result.scalars().all()
    return charts