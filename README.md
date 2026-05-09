# Sales Report Agent

An automated weekly sales report generator powered by Mistral AI and scheduled email delivery.

## Features

- 📊 Reads sales data from CSV
- 🤖 Analyzes data with Mistral AI
- 📧 Sends **professionally formatted HTML emails** with responsive design
- ⏰ Scheduled execution (weekly on Monday at 8am)
- 📝 Comprehensive logging
- 🔄 Retry logic for API failures
- ✅ Input validation and error handling

## Setup

### 1. Clone and Navigate
```bash
cd sales-report-agent
```

### 2. Create Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate  # Windows
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
```bash
cp .env.example .env
# Edit .env with your actual credentials
```

Required environment variables:
- `MISTRAL_API_KEY` - Your Mistral AI API key
- `EMAIL_SENDER` - Gmail address to send from
- `EMAIL_PASSWORD` - Gmail app password (not regular password if 2FA enabled)
- `EMAIL_RECIPIENTS` - Comma-separated list of recipients

### 5. Prepare Data
Create a CSV file at `data/sales.csv` with columns:
- `date` - Transaction date
- `product` - Product name
- `revenue` - Revenue amount
- `orders` - Number of orders

Example:
```csv
date,product,revenue,orders
2024-04-20,Widget A,1500.00,25
2024-04-20,Widget B,2000.00,40
```

## Usage

### Run Once (Test Mode)
```bash
TEST_MODE=true python main.py
```

### Run with Scheduler (Background)
```bash
python main.py
# Press Ctrl+C to stop
```

The scheduler will:
1. Run immediately on startup (for testing)
2. Then schedule weekly execution at Monday 8:00 AM

## Email Formatting

The system sends **professional HTML emails** with:

- 🎨 Modern, responsive design with gradient header
- 📊 Styled tables and metrics highlighting
- 📱 Mobile-friendly layout
- 🔄 Fallback to plain text for older email clients
- 📧 Professional branding and footer

Email clients that support HTML will display the formatted version, while others will see clean markdown text.

## Logging

Logs are written to both console and `sales_report.log` file with timestamps and severity levels.

## Error Handling

- Missing files → Clear error message pointing to `data/sales.csv`
- Missing columns → Lists required vs. found columns
- API failures → Retry logic (2 attempts by default)
- Email errors → Distinguishes authentication vs. SMTP errors
- All errors logged with context for debugging

## Development

### Adding Features
1. Keep modules focused (data → analysis → delivery)
2. Add type hints for clarity
3. Update docstrings with Args/Returns/Raises
4. Test with `TEST_MODE=true`

### Testing
```bash
# Create sample data
mkdir -p data
echo "date,product,revenue,orders
2024-04-20,Test Product,1000.00,10" > data/sales.csv

# Run test
TEST_MODE=true python main.py
```

## Troubleshooting

### Import Error: `cannot import name 'Mistral'`
- Ensure `mistralai==2.4.3` is installed: `pip install mistralai==2.4.3`

### Email Authentication Failed
- Gmail: Use App Passwords (not regular password) if 2FA is enabled
- See: https://support.google.com/accounts/answer/185833

### No module named 'schedule'
- Reinstall dependencies: `pip install -r requirements.txt`

### CSV file not found
- Create `data/sales.csv` with required columns
- Verify path and file permissions

## License

MIT
