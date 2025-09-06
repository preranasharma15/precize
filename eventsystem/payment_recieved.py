from .base_event import Event
from .event_types import EventType

class PaymentReceivedEvent(Event):
    def __init__(self, event_id: str, timestamp: str, order_id: str, amount_paid: float):
        super().__init__(event_id, timestamp, EventType.PaymentReceived)
        self.order_id = order_id
        self.amount_paid = amount_paid
