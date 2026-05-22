import pandas as pd
from typing import List
from ..schemas.finance import StockPriceCreate, CompanyAnalyticsCreate

def process_stock_data(raw_data: List[StockPriceCreate]) -> List[CompanyAnalyticsCreate]:
    """
    Process raw stock data to generate analytics like moving averages and daily returns.
    """
    if not raw_data:
        return []

    # Convert to DataFrame
    df = pd.DataFrame([item.model_dump() for item in raw_data])
    
    # Ensure data is sorted by date
    df['date'] = pd.to_datetime(df['date'])
    df = df.sort_values(by='date')
    
    # Forward fill missing values
    df = df.ffill()

    # Calculate metrics
    # 7-day moving average of close price
    df['moving_average_7d'] = df['close_price'].rolling(window=7, min_periods=1).mean()
    
    # 30-day moving average of close price
    df['moving_average_30d'] = df['close_price'].rolling(window=30, min_periods=1).mean()
    
    # Daily return percentage: (Today's Close - Yesterday's Close) / Yesterday's Close * 100
    df['daily_return_pct'] = df['close_price'].pct_change() * 100
    
    # 30-day volatility (standard deviation of daily returns)
    df['volatility_30d'] = df['daily_return_pct'].rolling(window=30, min_periods=1).std()
    
    # Fill any NaNs created by rolling operations or pct_change
    df = df.fillna(0.0)
    
    analytics_results = []
    for _, row in df.iterrows():
        analytics_record = CompanyAnalyticsCreate(
            ticker=row['ticker'],
            date=row['date'].date(),
            moving_average_7d=float(row['moving_average_7d']),
            moving_average_30d=float(row['moving_average_30d']),
            daily_return_pct=float(row['daily_return_pct']),
            volatility_30d=float(row['volatility_30d'])
        )
        analytics_results.append(analytics_record)
        
    return analytics_results
