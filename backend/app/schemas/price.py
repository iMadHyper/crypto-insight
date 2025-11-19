from pydantic import BaseModel, ConfigDict
from decimal import Decimal
from datetime import datetime


class PriceBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    last_updated: datetime
    current_price: Decimal

    price_change_24h: Decimal
    price_change_percentage_24h: Decimal

    total_volume: Decimal

    market_cap: Decimal
    market_cap_change_24h: Decimal
    market_cap_change_percentage_24h: Decimal

    ath: Decimal
    ath_change_percentage: Decimal | None
    ath_date: datetime

    atl: Decimal
    atl_change_percentage: Decimal | None
    atl_date: datetime

    low_24h: Decimal | None
    high_24h: Decimal | None

    circulating_supply: Decimal | None
    total_supply: Decimal | None


class PriceRead(PriceBase):
    pass


class PriceCreate(PriceBase):
    crypto_id: str