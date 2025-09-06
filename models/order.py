from typing import List
from datetime import datetime
from .item import Item
from .order_status import OrderStatus

class Order:
    def __init__(self, order_id: str, customer_id: str, items: List[Item], total_amount: float):
        self.order_id = order_id
        self.customer_id = customer_id
        self.items = items
        self.total_amount = total_amount
        self.status = OrderStatus.PENDING
        self.event_history = []
        self.last_updated = datetime.utcnow()

    def add_event(self, e: str):
        self.event_history.append(e)
        self.last_updated = datetime.utcnow()
