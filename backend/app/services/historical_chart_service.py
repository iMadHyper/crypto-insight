import asyncio

from app.schemas.historical_chart import HistoricalChartCreate, HistoricalChartRead

from app.repositories import historical_chart_repo

from app.db.session import get_sessionmaker
from sqlalchemy.ext.asyncio import AsyncSession

from app.services import crypto_service

from .coingecko_service import fetch_historical_chart_data


async def process_historical_charts(request_delay: int = 60):
    '''
    Fetcj amd save in db historical charts for every crypto in db
    '''
    SessionLocal = get_sessionmaker()

    async with SessionLocal() as session:
        cryptos = await crypto_service.read_cryptos(session)

        for crypto in cryptos:
            await process_historical_chart(session, crypto_id=crypto.id)
            await asyncio.sleep(request_delay)


async def process_historical_chart(session: AsyncSession, crypto_id: str):
    '''
    Fetch and store in db crypto_id historical charts
    '''
    data = await fetch_historical_chart_data(crypto_id)

    historical_charts: list[HistoricalChartCreate] = []
    
    for item in data:
        existing = await historical_chart_repo.get_crypto_historical_chart_by_timestamp(session, item.crypto_id, item.timestamp)
        if not existing:
            historical_charts.append(HistoricalChartCreate(**item.model_dump()))

    await historical_chart_repo.create_historical_charts(session, historical_charts)


async def read_crypto_historical_chart(session: AsyncSession, crypto_id: str) -> list[HistoricalChartRead] | None:
    '''
    Read crypto historical charts data
    '''
    result = await historical_chart_repo.get_crypto_historical_charts(session, crypto_id)

    if not result:
        return None

    validated = [HistoricalChartRead.model_validate(item) for item in result]

    return validated