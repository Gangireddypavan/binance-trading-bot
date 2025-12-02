import logging

logger = logging.getLogger(__name__)

def validate_symbol(symbol: str) -> str:
    """Validate and normalize symbol format."""
    if not symbol or not isinstance(symbol, str):
        raise ValueError("Symbol must be a non-empty string.")
    return symbol.upper()

def validate_side(side: str) -> str:
    """Validate order side (BUY/SELL)."""
    side = side.upper()
    if side not in ['BUY', 'SELL']:
        raise ValueError("Side must be 'BUY' or 'SELL'.")
    return side

def validate_quantity(quantity: float) -> float:
    """Validate order quantity."""
    try:
        qty = float(quantity)
    except ValueError:
        raise ValueError("Quantity must be a number.")
    
    if qty <= 0:
        raise ValueError("Quantity must be positive.")
    return qty

def validate_price(price: float) -> float:
    """Validate order price."""
    try:
        p = float(price)
    except ValueError:
        raise ValueError("Price must be a number.")
    
    if p <= 0:
        raise ValueError("Price must be positive.")
    return p

def validate_order_type(order_type: str) -> str:
    """Validate order type."""
    order_type = order_type.upper()
    valid_types = ['MARKET', 'LIMIT', 'STOP_LIMIT', 'STOP_MARKET', 'TAKE_PROFIT', 'TAKE_PROFIT_MARKET']
    if order_type not in valid_types:
        raise ValueError(f"Invalid order type. Must be one of: {', '.join(valid_types)}")
    return order_type
