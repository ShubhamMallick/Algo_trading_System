# Algorithmic Trading System

An automated algorithmic trading system that monitors Indian stocks, generates trading signals using technical indicators, and sends real-time alerts via Telegram.

## Features

- 📊 **Real-time Stock Data**: Fetches data from Yahoo Finance
- 📈 **Technical Analysis**: RSI, Moving Averages, MACD indicators
- 🤖 **Machine Learning**: Decision Tree model for price prediction
- 📱 **Telegram Alerts**: Real-time trading notifications
- 📋 **Google Sheets Logging**: Trade history tracking
- ⏰ **Automated Scheduling**: Daily execution at 10:00 AM

## Setup Instructions

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure Credentials

#### Telegram Bot Setup
1. Create a bot via [@BotFather](https://t.me/botfather)
2. Get your bot token and chat ID
3. Update `utils/config.py`:
```python
TELEGRAM_BOT_TOKEN = "your-bot-token"
TELEGRAM_CHAT_ID = "your-chat-id"
```

#### Google Sheets Setup
1. Create a Google Cloud Project
2. Enable Google Sheets API
3. Create a service account and download credentials
4. Rename the downloaded file to `google_credentials.json`
5. Share your Google Sheet with the service account email

### 3. Test the System
```bash
# Test Telegram integration
python test_run.py

# Run the main trading system
python main.py
```

## Security Notes

⚠️ **IMPORTANT**: Never commit sensitive credentials to Git!

- The `google_credentials.json` file is ignored by Git
- Use `google_credentials_template.json` as a reference
- Keep your actual credentials file local only

## Project Structure

```
algo_trading_system/
├── automation/          # Scheduling and Telegram alerts
├── data_fetch/          # Stock data retrieval
├── google_sheets/       # Trade logging
├── ml_model/           # Machine learning predictions
├── strategy/           # Technical analysis signals
├── utils/              # Configuration
├── main.py             # Main pipeline
└── test_run.py         # Test script
```

## Trading Strategy

- **Buy Signal**: RSI < 30 AND 20DMA > 50DMA
- **ML Features**: RSI, MACD, Volume
- **Target**: Next day price movement prediction
- **Stocks**: RELIANCE.NS, TCS.NS, INFY.NS

## License

This project is for educational purposes only. Use at your own risk.
