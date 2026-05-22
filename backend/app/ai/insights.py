import os
import json
import logging
import google.generativeai as genai
from typing import List, Dict
from datetime import date
from ..schemas.finance import CompanyAnalyticsCreate

logger = logging.getLogger(__name__)

def generate_insights(target_date: date, analytics_data: List[CompanyAnalyticsCreate]) -> Dict[str, str]:
    """
    Generates natural language insights from the analytics data using Google Gemini.
    """
    if not analytics_data:
        return {
            "summary": "No data available to generate insights.",
            "trend_analysis": "",
            "anomalies": ""
        }

    # Prepare data summary for the prompt
    data_summary = ""
    for item in analytics_data:
        data_summary += (
            f"Ticker: {item.ticker}\n"
            f"Close Price Daily Return: {item.daily_return_pct:.2f}%\n"
            f"30-day Volatility: {item.volatility_30d:.2f}\n"
            f"7-day Moving Avg: {item.moving_average_7d:.2f}\n"
            f"30-day Moving Avg: {item.moving_average_30d:.2f}\n"
            "-----------------\n"
        )

    prompt = f"""
    You are an expert financial analyst. Analyze the following daily stock analytics data for {target_date}:
    
    {data_summary}
    
    Based on this data, provide:
    1. A brief executive summary of the overall market movement across these tickers.
    2. A trend analysis detailing any significant moving average crossovers or patterns.
    3. Any anomalies or high volatility observations.
    
    Return ONLY a valid JSON object exactly with these keys: "summary", "trend_analysis", "anomalies".
    Do not wrap it in markdown code blocks. Just the raw JSON.
    """

    try:
        genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
        model = genai.GenerativeModel('gemini-1.5-flash')
        response = model.generate_content(
            prompt,
            generation_config={"response_mime_type": "application/json"}
        )
        
        content = response.text
        parsed = json.loads(content)
        
        return {
            "summary": parsed.get("summary", ""),
            "trend_analysis": parsed.get("trend_analysis", ""),
            "anomalies": parsed.get("anomalies", "")
        }

    except Exception as e:
        logger.error(f"Error generating AI insights with Gemini: {e}")
        return {
            "summary": f"Error generating insights due to API failure: {e}",
            "trend_analysis": "",
            "anomalies": ""
        }
