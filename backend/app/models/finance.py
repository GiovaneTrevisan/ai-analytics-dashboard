from sqlalchemy import Column, Integer, String, Float, Date, DateTime, Text, ForeignKey
from sqlalchemy.sql import func
from .base import Base

class StockPrice(Base):
    __tablename__ = "stock_prices"

    id = Column(Integer, primary_key=True, index=True)
    ticker = Column(String, index=True, nullable=False)
    date = Column(Date, index=True, nullable=False)
    open_price = Column(Float, nullable=True)
    high_price = Column(Float, nullable=True)
    low_price = Column(Float, nullable=True)
    close_price = Column(Float, nullable=True)
    volume = Column(Integer, nullable=True)

class CompanyAnalytics(Base):
    __tablename__ = "company_analytics"

    id = Column(Integer, primary_key=True, index=True)
    ticker = Column(String, index=True, nullable=False)
    date = Column(Date, index=True, nullable=False)
    moving_average_7d = Column(Float, nullable=True)
    moving_average_30d = Column(Float, nullable=True)
    daily_return_pct = Column(Float, nullable=True)
    volatility_30d = Column(Float, nullable=True)

class AIInsight(Base):
    __tablename__ = "ai_insights"

    id = Column(Integer, primary_key=True, index=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    target_date = Column(Date, nullable=False)
    summary = Column(Text, nullable=False)
    trend_analysis = Column(Text, nullable=True)
    anomalies = Column(Text, nullable=True)
