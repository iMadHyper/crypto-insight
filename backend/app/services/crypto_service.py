import asyncio

from app.schemas.cryptos import CryptoCreate, CryptoRead, CryptoUpdate, CryptoWithMarketDataRead
from app.schemas.price import PriceCreate, PriceRead

from app.repositories import crypto_repo, price_repo

from app.db.session import get_sessionmaker
from sqlalchemy.ext.asyncio import AsyncSession

from .coingecko_service import fetch_market_data, fetch_crypto_data


async def process_market_data():
    '''
    Fetch and store crypto market data
    '''
    data = await fetch_market_data()

    SessionLocal = get_sessionmaker()

    async with SessionLocal() as session:
        cryptos = await crypto_repo.get_cryptos_list(session)
        cryptos_id = [c.id for c in cryptos]
        data_ids = [d.id for d in data]
        
        for item in data:
            if item.id not in cryptos_id:
                crypto = CryptoCreate(**item.model_dump(), genesis_date=None, hashing_algorithm=None, is_top_100=True)
                await crypto_repo.create_crypto(session, crypto)
            else:
                crypto_update = CryptoUpdate(**item.model_dump())
                await crypto_repo.update_crypto(session, item.id, crypto_update)
            
            price = PriceCreate(**item.model_dump(), crypto_id=item.id)
            await price_repo.create_price(session, price)
        
        # set is_top_100=False if crypto in db not in top 100 by cap
        for crypto in cryptos:
            if crypto.id not in data_ids:
                crypto.is_top_100 = False
                crypto.market_cap_rank = None
            else:
                crypto.is_top_100 = True
        await session.commit()


async def process_cryptos_data(request_delay: int = 60):
    '''
    Fetch and store cryptos market data
    '''
    SessionLocal = get_sessionmaker()

    async with SessionLocal() as session:
        cryptos = await read_cryptos(session)

        for crypto in cryptos:
            print(f'Processing {crypto.id}')
            await process_crypto_data(session, crypto.id)
            print(f'✅ Finished processing {crypto.id}')
            await asyncio.sleep(request_delay)


async def process_crypto_data(session: AsyncSession, crypto_id: str):
    '''
    Fetch and update crypto data
    '''
    data = await fetch_crypto_data(crypto_id)

    update = CryptoUpdate(**data.model_dump())
    await crypto_repo.update_crypto(session, crypto_id, update)


async def read_cryptos(session: AsyncSession) -> list[CryptoRead]:
    result = await crypto_repo.get_cryptos_list(session)

    if not result:
        return None
    
    validated = [CryptoRead.model_validate(item) for item in result]
    return validated


async def read_cryptos_with_market_data(session: AsyncSession) -> list[CryptoWithMarketDataRead]:
    '''
    Read cryptos with current price
    '''
    result: list[CryptoWithMarketDataRead] = []

    rows = await crypto_repo.get_cryptos_with_market_data(session)

    for crypto, price in rows:
        validated_crypto = CryptoRead.model_validate(crypto)
        validated_price = PriceRead.model_validate(price)

        item = CryptoWithMarketDataRead(
            **validated_crypto.model_dump(), 
            **validated_price.model_dump()
        )

        result.append(item)

    return result


async def read_crypto(session: AsyncSession, crypto_id: str) -> CryptoRead | None:
    crypto = await crypto_repo.get_crypto(session, crypto_id)

    if not crypto:
        return None
    
    validated_crypto = CryptoRead.model_validate(crypto)

    return validated_crypto


async def read_crypto_with_market_data(session: AsyncSession, crypto_id: str) -> CryptoWithMarketDataRead | None:
    row = await crypto_repo.get_crypto_with_market_data(session, crypto_id)

    if not row:
        return None
    
    crypto, price = row
    validated_crypto = CryptoRead.model_validate(crypto)
    validated_price = PriceRead.model_validate(price)

    return CryptoWithMarketDataRead(
        **validated_crypto.model_dump(),
        **validated_price.model_dump()
    )


async def main():
    SessionLocal = get_sessionmaker()

    async with SessionLocal() as session:
        await process_crypto_data(session, 'ethereum')


if __name__ == '__main__':
    asyncio.run(main())