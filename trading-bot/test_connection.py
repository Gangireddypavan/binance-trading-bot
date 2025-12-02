import logging
from bot.client import FuturesClient
from config.settings import setup_logging

setup_logging()
logger = logging.getLogger(__name__)

def test_connection():
    print("Testing Binance Futures Testnet Connection...")
    try:
        client = FuturesClient()
        
        # Test 1: Get Balance
        balance, available = client.get_account_balance('USDT')
        print(f"✅ Connection Successful!")
        print(f"   USDT Balance: {balance}")
        print(f"   Available: {available}")

        # Test 2: Get Price
        symbol = 'BTCUSDT'
        price = client.get_current_price(symbol)
        print(f"✅ Price Check ({symbol}): {price}")

        print("\n🎉 Basic connectivity tests passed!")
        print("To test trading, please run 'python main.py' and use the interactive CLI.")

    except Exception as e:
        print(f"❌ Connection Failed: {e}")
        print("Please check your API keys in .env and ensure you are using Testnet keys.")

if __name__ == "__main__":
    test_connection()
