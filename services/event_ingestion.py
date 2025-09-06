import json
from eventsystem.event_types import EventType
from eventsystem.order_created import OrderCreatedEvent
from eventsystem.payment_recieved import PaymentReceivedEvent
from eventsystem.shipping_scheduled import ShippingScheduledEvent
from eventsystem.order_cancelled import OrderCancelledEvent
from models.item import Item

class EventIngestionService:
    def __init__(self, processor, events_file):
        self.processor = processor
        self.events_file = events_file

    def run(self):
        with open(self.events_file) as f:
            for line in f:
                if not line.strip(): continue
                event = self._parse(json.loads(line))
                if event: self.processor.process(event)

    def _parse(self, data):
        etype = data.get("eventType")
        if etype == EventType.OrderCreated:
            items = [Item(**i) for i in data["items"]]
            return OrderCreatedEvent(data["eventId"], data["timestamp"], data["orderId"], data["customerId"], items, data["totalAmount"])
        elif etype == EventType.PaymentReceived:
            return PaymentReceivedEvent(data["eventId"], data["timestamp"], data["orderId"], data["amountPaid"])
        elif etype == EventType.ShippingScheduled:
            return ShippingScheduledEvent(data["eventId"], data["timestamp"], data["orderId"], data["shippingDate"])
        elif etype == EventType.OrderCancelled:
            return OrderCancelledEvent(data["eventId"], data["timestamp"], data["orderId"], data["reason"])
        return None
