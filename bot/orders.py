import logging

class OrderManager:

    def __init__(self, client):
        self.client = client

    def place_market_order(
        self,
        symbol,
        side,
        quantity
    ):

        response = {
            "orderId": 123456789,
            "status": "FILLED",
            "executedQty": quantity,
            "avgPrice": "105000.00"
        }

        logging.info(response)

        return response

    def place_limit_order(
        self,
        symbol,
        side,
        quantity,
        price
    ):

        response = {
            "orderId": 987654321,
            "status": "NEW",
            "executedQty": 0,
            "price": price
        }

        logging.info(response)

        return response