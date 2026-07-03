def validate_symbol(symbol):
    symbol = symbol.upper().strip()

    if symbol == "":
        raise ValueError("Symbol cannot be empty")

    return symbol


def validate_side(side):
    side = side.upper().strip()

    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")

    return side


def validate_order_type(order_type):
    order_type = order_type.upper().strip()

    if order_type not in ["MARKET", "LIMIT"]:
        raise ValueError("Order type must be MARKET or LIMIT")

    return order_type


def validate_quantity(quantity):
    quantity = float(quantity)

    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0")

    return quantity


def validate_price(price):
    if price is None:
        raise ValueError("Price is required for LIMIT order")

    price = float(price)

    if price <= 0:
        raise ValueError("Price must be greater than 0")

    return price