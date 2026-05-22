from sqlalchemy.orm import Session
from typing import List
from ..models import finance as models
from ..schemas import finance as schemas

def save_stock_prices(db: Session, stock_prices: List[schemas.StockPriceCreate]):
    """
    Save raw stock prices to the database, avoiding duplicates based on ticker and date.
    """
    count = 0
    for sp in stock_prices:
        # Check if exists
        exists = db.query(models.StockPrice).filter_by(ticker=sp.ticker, date=sp.date).first()
        if not exists:
            db_record = models.StockPrice(
                ticker=sp.ticker,
                date=sp.date,
                open_price=sp.open_price,
                high_price=sp.high_price,
                low_price=sp.low_price,
                close_price=sp.close_price,
                volume=sp.volume
            )
            db.add(db_record)
            count += 1
            
    db.commit()
    return count

def save_company_analytics(db: Session, analytics: List[schemas.CompanyAnalyticsCreate]):
    """
    Save processed analytics to the database, avoiding duplicates.
    """
    count = 0
    for an in analytics:
        exists = db.query(models.CompanyAnalytics).filter_by(ticker=an.ticker, date=an.date).first()
        if not exists:
            db_record = models.CompanyAnalytics(
                ticker=an.ticker,
                date=an.date,
                moving_average_7d=an.moving_average_7d,
                moving_average_30d=an.moving_average_30d,
                daily_return_pct=an.daily_return_pct,
                volatility_30d=an.volatility_30d
            )
            db.add(db_record)
            count += 1
            
    db.commit()
    return count

def save_ai_insight(db: Session, target_date, insights_dict: dict):
    """
    Save AI generated insights to the database.
    """
    db_record = models.AIInsight(
        target_date=target_date,
        summary=insights_dict.get("summary", ""),
        trend_analysis=insights_dict.get("trend_analysis", ""),
        anomalies=insights_dict.get("anomalies", "")
    )
    db.add(db_record)
    db.commit()
    db.refresh(db_record)
    return db_record
