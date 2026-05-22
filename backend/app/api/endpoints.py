from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from typing import List
from ..database.session import get_db
from ..models import finance as models
from ..schemas import finance as schemas
from ..automation.scheduler import update_financial_data

router = APIRouter()

@router.get("/stock-prices/{ticker}", response_model=List[schemas.StockPriceResponse])
def get_stock_prices(ticker: str, limit: int = 100, db: Session = Depends(get_db)):
    """Retrieve raw stock prices for a specific ticker."""
    records = db.query(models.StockPrice).filter(models.StockPrice.ticker == ticker).order_by(models.StockPrice.date.desc()).limit(limit).all()
    if not records:
        raise HTTPException(status_code=404, detail="No data found for this ticker")
    return records

@router.get("/analytics/{ticker}", response_model=List[schemas.CompanyAnalyticsResponse])
def get_analytics(ticker: str, limit: int = 100, db: Session = Depends(get_db)):
    """Retrieve processed analytics for a specific ticker."""
    records = db.query(models.CompanyAnalytics).filter(models.CompanyAnalytics.ticker == ticker).order_by(models.CompanyAnalytics.date.desc()).limit(limit).all()
    if not records:
        raise HTTPException(status_code=404, detail="No analytics found for this ticker")
    return records

@router.post("/trigger-update")
def trigger_update(background_tasks: BackgroundTasks):
    """Manually trigger the financial data update process."""
    background_tasks.add_task(update_financial_data)
    return {"message": "Data update pipeline triggered successfully! It is running in the background."}
