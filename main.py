"""Main entry point for the sales report agent."""
import logging
import os
import sys
import time
from datetime import datetime

import schedule
from dotenv import load_dotenv

from analyzer import generate_report, load_sales_data
from emailer import send_report

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler("sales_report.log")
    ]
)
logger = logging.getLogger(__name__)

DATA_PATH = "data/sales.csv"


def run_weekly_report() -> None:
    """Execute the weekly sales report workflow."""
    logger.info("=" * 60)
    logger.info("Starting weekly sales report...")
    logger.info("=" * 60)
    
    try:
        # Step 1: Load the data
        logger.info("Step 1: Loading sales data...")
        csv_data = load_sales_data(DATA_PATH)
        logger.info("✓ Sales data loaded successfully")
        
        # Step 2: Generate report with Mistral
        logger.info("Step 2: Generating report with Mistral AI...")
        report = generate_report(csv_data)
        logger.info("✓ Report generated successfully")
        
        # Step 3: Send by email
        logger.info("Step 3: Sending report by email...")
        send_report(report)
        logger.info("✓ Report sent successfully")
        
        logger.info("=" * 60)
        logger.info("✓ Weekly report completed successfully!")
        logger.info("=" * 60)
        
    except FileNotFoundError as e:
        logger.error(f"File not found: {e}")
        logger.error(f"Please ensure {DATA_PATH} exists.")
    except ValueError as e:
        logger.error(f"Validation error: {e}")
    except Exception as e:
        logger.error(f"Unexpected error: {e}", exc_info=True)
        # In production, you could send an alert email here
        raise


def main() -> None:
    """Main scheduler loop."""
    logger.info(f"Initializing sales report scheduler at {datetime.now()}")
    
    # Check if running in test mode
    test_mode = os.environ.get("TEST_MODE", "").lower() == "true"
    
    if test_mode:
        logger.info("TEST_MODE enabled - running report immediately")
        run_weekly_report()
        logger.info("Test run complete. Exiting.")
        return
    
    # Run immediately once for initial test
    logger.info("Running initial report for testing...")
    run_weekly_report()
    
    # Schedule for every Monday at 8am
    schedule.every().monday.at("08:00").do(run_weekly_report)
    logger.info("Scheduler configured: Weekly reports at Monday 8:00 AM")
    logger.info("Scheduler running. Press Ctrl+C to exit.")
    
    try:
        while True:
            schedule.run_pending()
            time.sleep(60)  # Check every minute
    except KeyboardInterrupt:
        logger.info("Scheduler stopped by user")
    except Exception as e:
        logger.error(f"Scheduler error: {e}", exc_info=True)
        raise


if __name__ == "__main__":
    main()