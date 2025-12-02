import time
import logging
from bot.orders import OrderManager

logger = logging.getLogger(__name__)

class StrategyManager:
    def __init__(self, order_manager: OrderManager):
        self.order_manager = order_manager

    def execute_twap(self, symbol, side, total_quantity, duration_minutes, num_orders):
        """
        Execute a Time-Weighted Average Price (TWAP) strategy.
        Splits total_quantity into num_orders executed over duration_minutes.
        """
        try:
            logger.info(f"Starting TWAP: {side} {total_quantity} {symbol} over {duration_minutes} min in {num_orders} orders")
            
            if num_orders <= 0:
                raise ValueError("Number of orders must be positive.")
            if duration_minutes <= 0:
                raise ValueError("Duration must be positive.")

            chunk_size = total_quantity / num_orders
            interval_seconds = (duration_minutes * 60) / num_orders

            for i in range(num_orders):
                logger.info(f"TWAP Execution {i+1}/{num_orders}")
                self.order_manager.place_market_order(symbol, side, chunk_size)
                
                if i < num_orders - 1:
                    logger.info(f"Waiting {interval_seconds:.2f} seconds...")
                    time.sleep(interval_seconds)
            
            logger.info("TWAP Strategy Completed")
        except Exception as e:
            logger.error(f"TWAP Strategy Failed: {e}")
            raise
