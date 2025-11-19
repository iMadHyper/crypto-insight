from pydantic import BaseModel
from .price import PriceRead
from .cryptos import CryptoBase
from .historical_chart import HistoricalChartCreate

from decimal import Decimal
from datetime import date


class CoinGeckoMarketData(PriceRead, CryptoBase):
    id: str


class CoinGeckoCryptoData(CryptoBase):
    id: str
    genesis_date: date | None = None
    hashing_algorithm: str | None = None


class CoinGeckoCryptoHistoricalChartData(HistoricalChartCreate):
    pass