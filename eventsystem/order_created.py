from typing import List
from .base_event import Event
from .event_types import EventType
from models.item import Item

class OrderCreatedEvent(Event):
    def __init__(self, event_id: str, timestamp: str, order_id: str, customer_id: str, items: List[Item], total_amount: float):
        super().__init__(event_id, timestamp, EventType.OrderCreated)
        self.order_id = order_id
        self.customer_id = customer_id
        self.items = items
        self.total_amount = total_amount
