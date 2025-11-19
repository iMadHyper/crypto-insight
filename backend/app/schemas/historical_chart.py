from pydantic import BaseModel, ConfigDict

from decimal import Decimal
from datetime import datetime


class HistoricalChartBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    timestamp: datetime
    price: Decimal
    market_cap: Decimal
    total_volume: Decimal


class HistoricalChartRead(HistoricalChartBase):
    pass

class HistoricalChartCreate(HistoricalChartRead):
    crypto_id: str