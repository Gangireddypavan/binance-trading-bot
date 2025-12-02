import time
import logging
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from config.settings import API_KEY, API_SECRET, TESTNET

logger = logging.getLogger(__name__)

class FuturesClient:
    def __init__(self):
        """Initialize Binance Futures Client."""
        if not API_KEY or not API_SECRET:
            logger.warning("API credentials not found in environment variables.")
        
        self.client = Client(API_KEY, API_SECRET, testnet=TESTNET)
        logger.info(f"Initialized Futures Client (Testnet={TESTNET})")

    def _retry_request(self, func, *args, **kwargs):
        """Execute request with exponential backoff retry logic."""
        max_retries = 3
        for i in range(max_retries):
            try:
                return func(*args, **kwargs)
            except (BinanceAPIException, BinanceRequestException) as e:
                logger.error(f"API Error: {e}")
                if i == max_retries - 1:
                    raise
                wait_time = (2 ** i)
                logger.info(f"Retrying in {wait_time}s...")
                time.sleep(wait_time)
            except Exception as e:
                logger.error(f"Unexpected error: {e}")
                raise

    def get_account_balance(self, asset='USDT'):
        """Get balance for a specific asset."""
        try:
            account_info = self._retry_request(self.client.futures_account_balance)
            for balance in account_info:
                if balance['asset'] == asset:
                    return float(balance['balance']), float(balance['withdrawAvailable'])
            return 0.0, 0.0
        except Exception as e:
            logger.error(f"Failed to get balance: {e}")
            raise

    def get_current_price(self, symbol):
        """Get current price for a symbol."""
        try:
            ticker = self._retry_request(self.client.futures_symbol_ticker, symbol=symbol)
            return float(ticker['price'])
        except Exception as e:
            logger.error(f"Failed to get price for {symbol}: {e}")
            raise

    def get_position_info(self, symbol):
        """Get current position information."""
        try:
            positions = self._retry_request(self.client.futures_position_information, symbol=symbol)
            # API returns a list, usually with one item if symbol is specified
            if positions:
                return positions[0]
            return None
        except Exception as e:
            logger.error(f"Failed to get position info for {symbol}: {e}")
            raise

    def set_leverage(self, symbol, leverage):
        """Set leverage for a symbol."""
        try:
            response = self._retry_request(self.client.futures_change_leverage, symbol=symbol, leverage=leverage)
            logger.info(f"Leverage set to {leverage}x for {symbol}")
            return response
        except Exception as e:
            logger.error(f"Failed to set leverage: {e}")
            raise

    def change_margin_type(self, symbol, margin_type):
        """Change margin type (ISOLATED/CROSSED)."""
        try:
            # Check current margin type first to avoid error if already set
            # This is a simplification; in a real scenario we might catch the specific error "No need to change margin type"
            try:
                self._retry_request(self.client.futures_change_margin_type, symbol=symbol, marginType=margin_type)
                logger.info(f"Margin type set to {margin_type} for {symbol}")
            except BinanceAPIException as e:
                if "No need to change margin type" in str(e):
                    logger.info(f"Margin type already {margin_type} for {symbol}")
                else:
                    raise
        except Exception as e:
            logger.error(f"Failed to change margin type: {e}")
            raise
