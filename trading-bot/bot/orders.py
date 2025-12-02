import logging
from bot.client import FuturesClient
from bot.validators import validate_symbol, validate_side, validate_quantity, validate_price, validate_order_type

logger = logging.getLogger(__name__)

class OrderManager:
    def __init__(self, client: FuturesClient):
        self.client = client.client
        self.wrapper = client

    def place_market_order(self, symbol, side, quantity):
        """Place a Market Order."""
        try:
            symbol = validate_symbol(symbol)
            side = validate_side(side)
            quantity = validate_quantity(quantity)

            logger.info(f"Placing MARKET {side} order for {quantity} {symbol}")
            order = self.wrapper._retry_request(
                self.client.futures_create_order,
                symbol=symbol,
                side=side,
                type='MARKET',
                quantity=quantity
            )
            logger.info(f"Order placed: {order['orderId']}")
            return order
        except Exception as e:
            logger.error(f"Failed to place market order: {e}")
            raise

    def place_limit_order(self, symbol, side, quantity, price, time_in_force='GTC'):
        """Place a Limit Order."""
        try:
            symbol = validate_symbol(symbol)
            side = validate_side(side)
            quantity = validate_quantity(quantity)
            price = validate_price(price)

            logger.info(f"Placing LIMIT {side} order for {quantity} {symbol} at {price}")
            order = self.wrapper._retry_request(
                self.client.futures_create_order,
                symbol=symbol,
                side=side,
                type='LIMIT',
                timeInForce=time_in_force,
                quantity=quantity,
                price=price
            )
            logger.info(f"Order placed: {order['orderId']}")
            return order
        except Exception as e:
            logger.error(f"Failed to place limit order: {e}")
            raise

    def place_stop_limit_order(self, symbol, side, quantity, price, stop_price, time_in_force='GTC'):
        """Place a Stop-Limit Order."""
        try:
            symbol = validate_symbol(symbol)
            side = validate_side(side)
            quantity = validate_quantity(quantity)
            price = validate_price(price)
            stop_price = validate_price(stop_price)

            logger.info(f"Placing STOP_LIMIT {side} order for {quantity} {symbol} at {price} (Stop: {stop_price})")
            order = self.wrapper._retry_request(
                self.client.futures_create_order,
                symbol=symbol,
                side=side,
                type='STOP',  # Binance Futures uses STOP or STOP_MARKET. STOP usually requires price (limit).
                timeInForce=time_in_force,
                quantity=quantity,
                price=price,
                stopPrice=stop_price
            )
            logger.info(f"Order placed: {order['orderId']}")
            return order
        except Exception as e:
            logger.error(f"Failed to place stop-limit order: {e}")
            raise

    def cancel_order(self, symbol, order_id):
        """Cancel a specific order."""
        try:
            symbol = validate_symbol(symbol)
            logger.info(f"Cancelling order {order_id} for {symbol}")
            result = self.wrapper._retry_request(
                self.client.futures_cancel_order,
                symbol=symbol,
                orderId=order_id
            )
            return result
        except Exception as e:
            logger.error(f"Failed to cancel order: {e}")
            raise

    def get_open_orders(self, symbol):
        """Get all open orders for a symbol."""
        try:
            symbol = validate_symbol(symbol)
            orders = self.wrapper._retry_request(
                self.client.futures_get_open_orders,
                symbol=symbol
            )
            return orders
        except Exception as e:
            logger.error(f"Failed to get open orders: {e}")
            raise
