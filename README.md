"# binance-trading-bot" 
# Binance Futures Testnet Trading Bot

A production-ready Python trading bot for Binance Futures Testnet.

## Features
- **Order Types**: Market, Limit, Stop-Limit
- **Strategies**: TWAP (Time-Weighted Average Price)
- **Interface**: Interactive CLI with colored output
- **Safety**: Robust error handling, input validation, and logging
- **Configuration**: Environment-based settings

## Setup

1. **Clone the repository**
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Configure Environment**:
   - Copy `.env.example` to `.env`
   - Add your Testnet API Key and Secret from [testnet.binancefuture.com](https://testnet.binancefuture.com)
   ```ini
   BINANCE_API_KEY=your_key
   BINANCE_API_SECRET=your_secret
   TESTNET=True
   ```

## Usage

Run the bot:
```bash
python main.py
```

### CLI Menu
- **View Balance**: Check USDT balance and available margin.
- **Place Order**: Interactive prompts for Market, Limit, and Stop-Limit orders.
- **Manage Open Orders**: View and cancel active orders.
- **Advanced Strategies**: Execute TWAP algorithms.

## Project Structure
```
trading-bot/
├── bot/
│   ├── client.py       # API Wrapper
│   ├── orders.py       # Order Logic
│   ├── validators.py   # Input Validation
│   └── strategies.py   # TWAP Strategy
├── config/
│   └── settings.py     # Configuration
├── ui/
│   └── cli.py          # CLI Interface
├── logs/               # Log files
├── main.py             # Entry point
└── requirements.txt
```

## Logging
Logs are saved to `logs/trading.log` and printed to the console.
