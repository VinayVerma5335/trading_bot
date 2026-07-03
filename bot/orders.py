from binance.enums import *
from binance.exceptions import BinanceAPIException
from bot.client import client
from bot.logging_config import logger
import requests


def place_market_order(symbol, side, quantity):
    try:
        logger.info(
            f"Market Order Request: Symbol={symbol}, Side={side}, Quantity={quantity}"
        )

        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type=ORDER_TYPE_MARKET,
            quantity=quantity
        )

        logger.info(f"Market Order Response: {order}")

        return order

    except BinanceAPIException as e:
        logger.error(f"Binance API Error: {e}")
        raise

    except requests.exceptions.RequestException as e:
        logger.error(f"Network Error: {e}")
        raise

    except Exception as e:
        logger.error(f"Unexpected Error: {e}")
        raise


def place_limit_order(symbol, side, quantity, price):
    try:
        logger.info(
            f"Limit Order Request: Symbol={symbol}, Side={side}, Quantity={quantity}, Price={price}"
        )

        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type=ORDER_TYPE_LIMIT,
            quantity=quantity,
            price=price,
            timeInForce=TIME_IN_FORCE_GTC
        )

        logger.info(f"Limit Order Response: {order}")

        return order

    except BinanceAPIException as e:
        logger.error(f"Binance API Error: {e}")
        raise

    except requests.exceptions.RequestException as e:
        logger.error(f"Network Error: {e}")
        raise

    except Exception as e:
        logger.error(f"Unexpected Error: {e}")
        raise