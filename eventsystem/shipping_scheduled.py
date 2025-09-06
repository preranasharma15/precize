from datetime import datetime
from .base_event import Event
from .event_types import EventType

class ShippingScheduledEvent(Event):
    def __init__(self, event_id: str, timestamp: str, order_id: str, shipping_date: str):
        super().__init__(event_id, timestamp, EventType.ShippingScheduled)
        self.order_id = order_id
        self.shipping_date = datetime.fromisoformat(shipping_date.replace("Z", "+00:00"))
