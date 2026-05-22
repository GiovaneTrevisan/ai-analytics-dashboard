from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger
import logging
from ..database.session import SessionLocal
from ..services.yahoo_finance import finance_client
from ..services.data_processing import process_stock_data
from ..database.crud import save_stock_prices, save_company_analytics, save_ai_insight
from ..ai.insights import generate_insights
from datetime import date

logger = logging.getLogger(__name__)

# Target tickers to track
TARGET_TICKERS = ["AAPL", "MSFT", "GOOGL", "AMZN"]

def update_financial_data():
    """Job to fetch, process and save financial data."""
    logger.info("Starting scheduled financial data update...")
    db = SessionLocal()
    all_analytics = []
    try:
        for ticker in TARGET_TICKERS:
            logger.info(f"Fetching data for {ticker}...")
            # Fetch last 30 days to ensure moving averages can be calculated
            raw_data = finance_client.fetch_historical_data(ticker, period="1mo")
            if raw_data:
                saved_raw = save_stock_prices(db, raw_data)
                logger.info(f"Saved {saved_raw} new raw records for {ticker}.")
                
                # Process data
                analytics = process_stock_data(raw_data)
                all_analytics.extend(analytics)
                saved_analytics = save_company_analytics(db, analytics)
                logger.info(f"Saved {saved_analytics} new analytics records for {ticker}.")
            else:
                logger.warning(f"No data returned for {ticker}.")
        
        # Generate AI insights based on the latest data
        if all_analytics:
            logger.info("Generating AI Insights...")
            target_date = date.today()
            
            # Filter analytics to only include the latest date available for each ticker
            latest_analytics = []
            for ticker in TARGET_TICKERS:
                ticker_data = [a for a in all_analytics if a.ticker == ticker]
                if ticker_data:
                    latest_record = max(ticker_data, key=lambda x: x.date)
                    latest_analytics.append(latest_record)
                    target_date = latest_record.date # use the last available date in data
            
            insights_dict = generate_insights(target_date, latest_analytics)
            save_ai_insight(db, target_date, insights_dict)
            logger.info("AI Insights generated and saved.")
                
    except Exception as e:
        logger.error(f"Error during financial data update: {e}")
        db.rollback()
    finally:
        db.close()
    logger.info("Finished scheduled financial data update.")

def start_scheduler():
    scheduler = AsyncIOScheduler()
    
    # Run the job every day at 18:00 (6 PM) after markets close
    scheduler.add_job(
        update_financial_data,
        trigger=CronTrigger(hour=18, minute=0),
        id="update_financial_data_job",
        name="Update Financial Data",
        replace_existing=True
    )
    
    # We could also add a start-up run here for demonstration purposes, 
    # but we'll leave it to just the scheduled cron for production setup.
    
    scheduler.start()
    logger.info("Scheduler started.")
