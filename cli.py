import click
import logging

from bot.orders import OrderManager
from bot.validators import *
from bot.logging_config import setup_logger

setup_logger()

@click.command()
@click.option("--symbol", required=True)
@click.option("--side", required=True)
@click.option("--order_type", required=True)
@click.option("--quantity", type=float, required=True)
@click.option("--price", type=float)

def main(
    symbol,
    side,
    order_type,
    quantity,
    price
):

    try:

        validate_side(side)
        validate_order_type(order_type)
        validate_quantity(quantity)

        order_manager = OrderManager(None)

        print("\nOrder Summary")
        print("----------------")
        print(f"Symbol: {symbol}")
        print(f"Side: {side}")
        print(f"Type: {order_type}")
        print(f"Quantity: {quantity}")

        if order_type == "MARKET":

            response = order_manager.place_market_order(
                symbol,
                side,
                quantity
            )

        else:

            if price is None:
                raise ValueError(
                    "Price required for LIMIT order"
                )

            response = order_manager.place_limit_order(
                symbol,
                side,
                quantity,
                price
            )

        print("\nSUCCESS")
        print("Order ID:", response["orderId"])
        print("Status:", response["status"])
        print("Executed Qty:", response.get("executedQty"))

    except Exception as e:

        logging.error(str(e))

        print("\nFAILED")
        print(e)

if __name__ == "__main__":
    main()