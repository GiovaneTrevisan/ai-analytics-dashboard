from pydantic import BaseModel, ConfigDict
from datetime import date
from typing import Optional

class StockPriceBase(BaseModel):
    ticker: str
    date: date
    open_price: Optional[float] = None
    high_price: Optional[float] = None
    low_price: Optional[float] = None
    close_price: Optional[float] = None
    volume: Optional[int] = None

class StockPriceCreate(StockPriceBase):
    pass

class StockPriceResponse(StockPriceBase):
    id: int
    
    model_config = ConfigDict(from_attributes=True)

class CompanyAnalyticsBase(BaseModel):
    ticker: str
    date: date
    moving_average_7d: Optional[float] = None
    moving_average_30d: Optional[float] = None
    daily_return_pct: Optional[float] = None
    volatility_30d: Optional[float] = None

class CompanyAnalyticsCreate(CompanyAnalyticsBase):
    pass

class CompanyAnalyticsResponse(CompanyAnalyticsBase):
    id: int
    
    model_config = ConfigDict(from_attributes=True)
