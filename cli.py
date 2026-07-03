import argparse
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

from bot.orders import place_market_order, place_limit_order
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)

console = Console()

# -------------------------
# Argument Parser
# -------------------------
parser = argparse.ArgumentParser(
    description="Binance Futures Testnet Trading Bot"
)

parser.add_argument(
    "--symbol",
    required=True,
    help="Trading Symbol (e.g. BTCUSDT)"
)

parser.add_argument(
    "--side",
    required=True,
    help="BUY or SELL"
)

parser.add_argument(
    "--type",
    required=True,
    help="MARKET or LIMIT"
)

parser.add_argument(
    "--qty",
    required=True,
    type=float,
    help="Order Quantity"
)

parser.add_argument(
    "--price",
    type=float,
    help="Price (Required for LIMIT Order)"
)

args = parser.parse_args()

try:

    # -------------------------
    # Input Validation
    # -------------------------
    symbol = validate_symbol(args.symbol)
    side = validate_side(args.side)
    order_type = validate_order_type(args.type)
    quantity = validate_quantity(args.qty)

    console.print(
        Panel.fit(
            "[bold cyan]Binance Futures Testnet Trading Bot[/bold cyan]"
        )
    )

    # -------------------------
    # Request Summary
    # -------------------------
    request_table = Table(title="Order Request")

    request_table.add_column("Field", style="cyan", justify="left")
    request_table.add_column("Value", style="green", justify="left")

    request_table.add_row("Symbol", symbol)
    request_table.add_row("Side", side)
    request_table.add_row("Order Type", order_type)
    request_table.add_row("Quantity", str(quantity))

    if order_type == "LIMIT":
        price = validate_price(args.price)
        request_table.add_row("Price", str(price))

    console.print(request_table)

    # -------------------------
    # Place Order
    # -------------------------
    if order_type == "MARKET":

        response = place_market_order(
            symbol=symbol,
            side=side,
            quantity=quantity
        )

    else:

        response = place_limit_order(
            symbol=symbol,
            side=side,
            quantity=quantity,
            price=price
        )

    # -------------------------
    # Response Table
    # -------------------------
    response_table = Table(title="Order Response")

    response_table.add_column("Field", style="cyan")
    response_table.add_column("Value", style="yellow")

    response_table.add_row("Order ID", str(response.get("orderId")))
    response_table.add_row("Status", str(response.get("status")))
    response_table.add_row("Executed Qty", str(response.get("executedQty")))
    response_table.add_row("Average Price", str(response.get("avgPrice", "N/A")))

    console.print(response_table)

    console.print(
        "\n[bold green]✓ Order Placed Successfully[/bold green]"
    )

except ValueError as e:

    console.print(
        f"\n[bold red]Validation Error:[/bold red] {e}"
    )

except Exception as e:

    console.print(
        f"\n[bold red]Order Failed:[/bold red] {e}"
    )