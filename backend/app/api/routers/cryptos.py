from fastapi import APIRouter, HTTPException
from app.db.session import AsyncSessionDep
from app.schemas.cryptos import CryptoRead, CryptoWithMarketDataRead
from app.schemas.historical_chart import HistoricalChartRead

from app.services import crypto_service, historical_chart_service

from typing import Any


router = APIRouter()


@router.get('/')
async def main():
    return {'status': 'ok'}


@router.get('/cryptos', response_model=list[CryptoRead])
async def get_cryptos(session: AsyncSessionDep) -> Any:
    '''
    Returns cryptos list
    '''
    cryptos = await crypto_service.read_cryptos(session)

    return cryptos


@router.get('/cryptos/markets', response_model=list[CryptoWithMarketDataRead])
async def get_cryptos(session: AsyncSessionDep) -> Any:
    '''
    Returns cryptos list with market data
    '''
    cryptos = await crypto_service.read_cryptos_with_market_data(session)

    return cryptos


@router.get('/cryptos/{crypto_id}', response_model=CryptoRead)
async def get_crypto(session: AsyncSessionDep, crypto_id: str) -> Any:
    '''
    Returns crypto info
    '''
    crypto = await crypto_service.read_crypto(session, crypto_id)

    if not crypto:
        raise HTTPException(status_code=404, detail='Item not found')

    return crypto


@router.get('/cryptos/{crypto_id}/markets', response_model=CryptoWithMarketDataRead)
async def get_crypto(session: AsyncSessionDep, crypto_id: str) -> Any:
    '''
    Returns crypto with market data
    '''
    crypto = await crypto_service.read_crypto_with_market_data(session, crypto_id)

    if not crypto:
        raise HTTPException(status_code=404, detail='Item not found')

    return crypto


@router.get('/cryptos/{crypto_id}/historical_chart', response_model=list[HistoricalChartRead])
async def get_crypto_charts(session: AsyncSessionDep, crypto_id: str) -> Any:
    '''
    Crypto historical chart info
    '''
    charts = await historical_chart_service.read_crypto_historical_chart(session, crypto_id)

    if not charts:
        raise HTTPException(status_code=404, detail='Items not found')

    return charts