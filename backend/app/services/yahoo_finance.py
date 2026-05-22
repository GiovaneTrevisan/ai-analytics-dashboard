import yfinance as yf
import pandas as pd
from typing import List
from ..schemas.finance import StockPriceCreate

class YahooFinanceClient:
    def __init__(self):
        pass

    def fetch_historical_data(self, ticker: str, period: str = "1mo", interval: str = "1d") -> List[StockPriceCreate]:
        """
        Fetches historical data for a given ticker and validates it using Pydantic.
        """
        stock = yf.Ticker(ticker)
        history: pd.DataFrame = stock.history(period=period, interval=interval)
        
        results = []
        if history.empty:
            return results
            
        # Reset index to get Date as a column
        history = history.reset_index()
        
        for _, row in history.iterrows():
            # Handle timezone-aware datetimes by extracting the date part
            record_date = row['Date'].date() if pd.notnull(row['Date']) else None
            
            if record_date:
                # Ensure values aren't NaN
                open_p = float(row['Open']) if not pd.isna(row['Open']) else None
                high_p = float(row['High']) if not pd.isna(row['High']) else None
                low_p = float(row['Low']) if not pd.isna(row['Low']) else None
                close_p = float(row['Close']) if not pd.isna(row['Close']) else None
                vol = int(row['Volume']) if not pd.isna(row['Volume']) else None
                
                stock_record = StockPriceCreate(
                    ticker=ticker,
                    date=record_date,
                    open_price=open_p,
                    high_price=high_p,
                    low_price=low_p,
                    close_price=close_p,
                    volume=vol
                )
                results.append(stock_record)
                
        return results

finance_client = YahooFinanceClient()
