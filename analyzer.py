"""Sales data analyzer using Mistral AI."""
import logging
import os
from datetime import date
from typing import Optional

import pandas as pd
from mistralai.client import Mistral

# Configure logging
logger = logging.getLogger(__name__)

# Initialize Mistral client (lazy loading)
_client = None


def _get_client() -> Mistral:
    """Lazy-load Mistral client on first use."""
    global _client
    if _client is None:
        api_key = os.environ.get("MISTRAL_API_KEY")
        if not api_key:
            raise ValueError("MISTRAL_API_KEY environment variable not set")
        _client = Mistral(api_key=api_key)
    return _client

SYSTEM_PROMPT = """You are a sales report analyst. You receive raw CSV sales data 
and produce a concise weekly report. Always format your response as clean markdown.
Structure: Summary metrics → Key trends → Anomalies → One recommendation.
Never invent numbers. If data is missing or malformed, flag it clearly."""

REQUIRED_COLUMNS = ["date", "product", "revenue", "orders"]
MAX_ROWS = 500  # Limit to avoid token overflow


def load_sales_data(filepath: str) -> str:
    """Load CSV and return as a clean string for the model.
    
    Args:
        filepath: Path to the CSV file.
        
    Returns:
        CSV data as a string.
        
    Raises:
        FileNotFoundError: If file doesn't exist.
        ValueError: If required columns are missing.
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Sales data file not found: {filepath}")
    
    try:
        df = pd.read_csv(filepath)
    except pd.errors.EmptyDataError:
        raise ValueError(f"CSV file is empty: {filepath}")
    except Exception as e:
        raise ValueError(f"Failed to parse CSV file: {e}")
    
    # Validate required columns
    missing_cols = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing_cols:
        raise ValueError(f"Missing required columns: {missing_cols}. Found: {list(df.columns)}")
    
    # Check for empty dataframe
    if df.empty:
        raise ValueError("CSV contains no data rows")
    
    logger.info(f"Loaded {len(df)} rows from {filepath}")
    
    # Limit rows to avoid token overflow
    df = df.tail(MAX_ROWS)
    logger.info(f"Using last {len(df)} rows for analysis")
    
    return df.to_csv(index=False)


def generate_report(csv_data: str, retries: int = 2) -> str:
    """Send data to Mistral and get back the report.
    
    Args:
        csv_data: CSV data as a string.
        retries: Number of retry attempts on failure.
        
    Returns:
        Generated report as markdown.
        
    Raises:
        ValueError: If API call fails after retries.
    """
    week_ending = date.today().strftime("%B %d, %Y")
    
    user_message = f"""Please analyze this sales data and generate the weekly report.
Week ending: {week_ending}

Data:
{csv_data}"""
    
    client = _get_client()
    
    for attempt in range(retries):
        try:
            logger.info(f"Sending data to Mistral (attempt {attempt + 1}/{retries})...")
            response = client.chat.complete(
                model="mistral-small-latest",
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": user_message}
                ],
                temperature=0.2  # Low temperature = consistent, factual output
            )
            
            if not response.choices or not response.choices[0].message:
                raise ValueError("Empty response from Mistral API")
            
            report = response.choices[0].message.content
            logger.info("Report generated successfully")
            return report
            
        except Exception as e:
            if attempt < retries - 1:
                logger.warning(f"API call failed (attempt {attempt + 1}): {e}. Retrying...")
            else:
                logger.error(f"API call failed after {retries} attempts: {e}")
                raise ValueError(f"Failed to generate report: {e}")