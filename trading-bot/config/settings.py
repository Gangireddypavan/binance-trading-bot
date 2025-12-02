import os
import logging
from logging.handlers import RotatingFileHandler
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configuration Constants
API_KEY = os.getenv("BINANCE_API_KEY")
API_SECRET = os.getenv("BINANCE_API_SECRET")
TESTNET = os.getenv("TESTNET", "True").lower() == "true"
DEFAULT_LEVERAGE = int(os.getenv("DEFAULT_LEVERAGE", 10))
MARGIN_TYPE = os.getenv("MARGIN_TYPE", "ISOLATED")
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO").upper()

# Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG_DIR = os.path.join(BASE_DIR, "logs")
LOG_FILE = os.path.join(LOG_DIR, "trading.log")

# Ensure log directory exists
os.makedirs(LOG_DIR, exist_ok=True)

def setup_logging():
    """Configure logging for file and console output."""
    logger = logging.getLogger()
    logger.setLevel(getattr(logging, LOG_LEVEL))

    # Formatter
    formatter = logging.Formatter(
        '[%(asctime)s] [%(levelname)s] [%(module)s] %(message)s'
    )

    # File Handler (Rotating)
    file_handler = RotatingFileHandler(
        LOG_FILE, maxBytes=10*1024*1024, backupCount=5
    )
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    # Console Handler
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    logging.info("Logging setup complete.")

# Initialize logging immediately
setup_logging()
