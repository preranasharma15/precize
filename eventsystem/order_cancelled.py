from .base_event import Event
from .event_types import EventType

class OrderCancelledEvent(Event):
    def __init__(self, event_id: str, timestamp: str, order_id: str, reason: str):
        super().__init__(event_id, timestamp, EventType.OrderCancelled)
        self.order_id = order_id
        self.reason = reason
