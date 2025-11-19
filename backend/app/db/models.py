from sqlalchemy import Column, ForeignKey, Integer, String, TIMESTAMP, Numeric, Date, Boolean
from sqlalchemy.orm import relationship
from .session import Base


class Crypto(Base):
    __tablename__ = 'cryptos'
    
    id = Column(String, primary_key=True, index=True)
    symbol =  Column(String)
    name = Column(String, nullable=False)
    image = Column(String, nullable=True)
    market_cap_rank = Column(Integer) # capitalization rank
    max_supply = Column(Numeric(20, 2))

    genesis_date = Column(Date)
    hashing_algorithm = Column(String)
    
    is_top_100 = Column(Boolean, default=True)
    
    prices = relationship("Price", back_populates="crypto")
    historical_charts = relationship("HistoricalChart", back_populates="crypto")
    
    
class Price(Base):
    __tablename__ = 'prices'
    
    id = Column(Integer, primary_key=True, index=True)
    crypto_id = Column(String, ForeignKey('cryptos.id', ondelete="CASCADE"), index=True)

    last_updated = Column(TIMESTAMP(timezone=True), nullable=False, index=True)
    current_price = Column(Numeric(18, 8), nullable=False)

    market_cap = Column(Numeric(20, 2)) # capitalization
    market_cap_change_24h = Column(Numeric(20, 2))
    market_cap_change_percentage_24h = Column(Numeric(5, 2))

    price_change_24h = Column(Numeric(20, 2))
    price_change_percentage_24h = Column(Numeric(5, 2))

    total_volume = Column(Numeric(20, 4))

    ath = Column(Numeric(18, 8)) # all time high
    ath_change_percentage = Column(Numeric(18,8))
    ath_date = Column(TIMESTAMP(timezone=True))

    atl = Column(Numeric(18, 8)) # all time low
    atl_change_percentage = Column(Numeric(18,8))
    atl_date = Column(TIMESTAMP(timezone=True))

    low_24h = Column(Numeric(18,8), default=0)
    high_24h = Column(Numeric(18,8), default=0)

    circulating_supply = Column(Numeric(20, 2))
    total_supply = Column(Numeric(20, 2))
    
    crypto = relationship("Crypto", back_populates="prices")


class HistoricalChart(Base):
    __tablename__ = 'historical_charts'

    id = Column(Integer, primary_key=True, index=True)
    crypto_id = Column(String, ForeignKey('cryptos.id', ondelete="CASCADE"), index=True)

    timestamp = Column(TIMESTAMP(timezone=True), nullable=False, index=True)

    price = Column(Numeric(18, 8), nullable=False)
    market_cap = Column(Numeric(20, 2))
    total_volume = Column(Numeric(20, 4))

    crypto = relationship("Crypto", back_populates="historical_charts")