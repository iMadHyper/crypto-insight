from app.db.models import Crypto, Price
from app.schemas.cryptos import CryptoUpdate, CryptoCreate

from sqlalchemy import select, desc
from sqlalchemy.orm import aliased
from sqlalchemy.ext.asyncio import AsyncSession


async def create_crypto(session: AsyncSession, crypto_data: CryptoCreate) -> Crypto:
    crypto = Crypto(**crypto_data.model_dump())
    session.add(crypto)
    await session.commit()
    await session.refresh(crypto)
    return crypto


async def update_crypto(session: AsyncSession, crypto_id: str, data: CryptoUpdate) -> Crypto | None:
    crypto = await get_crypto(session, crypto_id)

    if not crypto:
        return None
    
    update_data = data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(crypto, key, value)
    
    await session.commit()
    await session.refresh(crypto)
    return crypto


async def get_crypto(session: AsyncSession, crypto_id: str) -> Crypto | None:
    '''
    Returns crypto
    '''
    result = await session.execute(
        select(Crypto)
        .where(Crypto.id == crypto_id)
    )
    return result.scalar_one_or_none()


async def get_cryptos_list(session: AsyncSession) -> list[Crypto]:
    '''
    Returns cryptos list
    '''
    result = await session.execute(select(Crypto).order_by(desc(Crypto.is_top_100), Crypto.market_cap_rank))
    cryptos: list[Crypto] = result.scalars().all()
    return cryptos


async def get_crypto_with_market_data(session: AsyncSession, crypto_id: str) -> tuple[Crypto, Price] | None:
    '''
    Returns crypto with market data
    '''
    subq = (
        select(Price)
        .where(Price.crypto_id == crypto_id)
        .order_by(desc(Price.last_updated))
        .limit(1)
        .subquery()
    )
    latest_price = aliased(Price, subq)

    stmt = (
        select(Crypto, latest_price)
        .join(latest_price, latest_price.crypto_id == Crypto.id)
        .where(Crypto.id == crypto_id)
    )

    result = await session.execute(stmt)
    return result.one_or_none()


async def get_cryptos_with_market_data(session: AsyncSession) -> list[tuple[Crypto, Price]]:
    '''
    Returns cryptos with market data
    '''
    subq = (
        select(Price)
        .distinct(Price.crypto_id)
        .order_by(Price.crypto_id, desc(Price.last_updated))
        .subquery()
    )

    latest_price = aliased(Price, subq)

    stmt = (
        select(Crypto, latest_price)
        .join(latest_price, latest_price.crypto_id == Crypto.id)
        .order_by(desc(Crypto.is_top_100), Crypto.market_cap_rank)
        # .where(Crypto.is_top_100 == True)
    )

    result = await session.execute(stmt)
    return result.all()