from pydantic import BaseModel, ConfigDict
from decimal import Decimal
from datetime import date
from .price import PriceRead, PriceBase


# Schema to share
class CryptoBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    symbol: str | None = None
    name: str | None = None
    image: str | None = None
    market_cap_rank: int | None = None
    max_supply: Decimal | None = None
    

# Schema to add to db
class CryptoCreate(CryptoBase):
    id: str
    genesis_date: date | None = None
    hashing_algorithm: str | None = None
    is_top_100: bool | None = None


# Schema to return from api
class CryptoRead(CryptoBase):
    id: str
    genesis_date: date | None = None
    hashing_algorithm: str | None = None
    is_top_100: bool | None = None


class CryptoWithMarketDataRead(CryptoRead, PriceRead):
    pass


# Schema to update in db
class CryptoUpdate(CryptoBase):
    genesis_date: date | None = None
    hashing_algorithm: str | None = None
    is_top_100: bool | None = None