# models.py
from enum import Enum
from typing import List
from pydantic import BaseModel


class OrderStatus(str, Enum):
    PENDING = "PENDING"
    PAID = "PAID"
    PARTIALLY_PAID = "PARTIALLY_PAID"
    SHIPPED = "SHIPPED"
    CANCELLED = "CANCELLED"


class Item(BaseModel):
    itemId: str
    qty: int


class Order(BaseModel):
    orderId: str
    customerId: str
    items: List[Item]
    totalAmount: float
    status: OrderStatus
    eventHistory: List[str] = []


# events.py
from datetime import datetime
from pydantic import BaseModel
from typing import List, Optional
from models import Item


class Event(BaseModel):
    eventId: str
    timestamp: datetime
    eventType: str


class OrderCreatedEvent(Event):
    orderId: str
    customerId: str
    items: List[Item]
    totalAmount: float


class PaymentReceivedEvent(Event):
    orderId: str
    amountPaid: float


class ShippingScheduledEvent(Event):
    orderId: str
    shippingDate: datetime


class OrderCancelledEvent(Event):
    orderId: str
    reason: str


# observers.py
from models import Order


class Observer:
    def update(self, order: Order, event: str):
        raise NotImplementedError


class LoggerObserver(Observer):
    def update(self, order: Order, event: str):
        print(f"[Logger] Event processed for Order {order.orderId}: {event} | Status: {order.status}")


class AlertObserver(Observer):
    def update(self, order: Order, event: str):
        print(f"[ALERT] Sending alert for Order {order.orderId}: Status changed to {order.status}")


# processor.py
from typing import Dict, List
from models import Order, OrderStatus
from events import OrderCreatedEvent, PaymentReceivedEvent, ShippingScheduledEvent, OrderCancelledEvent, Event
from observers import Observer


class EventProcessor:
    def __init__(self):
        self.orders: Dict[str, Order] = {}
        self.observers: List[Observer] = []

    def register_observer(self, observer: Observer):
        self.observers.append(observer)

    def notify_observers(self, order: Order, event: str):
        for obs in self.observers:
            obs.update(order, event)

    def process(self, event: Event):
        if isinstance(event, OrderCreatedEvent):
            order = Order(
                orderId=event.orderId,
                customerId=event.customerId,
                items=event.items,
                totalAmount=event.totalAmount,
                status=OrderStatus.PENDING,
                eventHistory=[event.eventId],
            )
            self.orders[event.orderId] = order
            self.notify_observers(order, "Order Created")

        elif isinstance(event, PaymentReceivedEvent):
            order = self.orders.get(event.orderId)
            if not order:
                print(f"Unknown order {event.orderId}")
                return
            if event.amountPaid == order.totalAmount:
                order.status = OrderStatus.PAID
            elif event.amountPaid < order.totalAmount:
                order.status = OrderStatus.PARTIALLY_PAID
            order.eventHistory.append(event.eventId)
            self.notify_observers(order, "Payment Received")

        elif isinstance(event, ShippingScheduledEvent):
            order = self.orders.get(event.orderId)
            if not order:
                print(f"Unknown order {event.orderId}")
                return
            order.status = OrderStatus.SHIPPED
            order.eventHistory.append(event.eventId)
            self.notify_observers(order, "Shipping Scheduled")

        elif isinstance(event, OrderCancelledEvent):
            order = self.orders.get(event.orderId)
            if not order:
                print(f"Unknown order {event.orderId}")
                return
            order.status = OrderStatus.CANCELLED
            order.eventHistory.append(event.eventId)
            self.notify_observers(order, f"Order Cancelled: {event.reason}")

        else:
            print(f"Unsupported event type: {event.eventType}")


# main.py
import json
from events import OrderCreatedEvent, PaymentReceivedEvent, ShippingScheduledEvent, OrderCancelledEvent
from services import EventProcessor
from observers import LoggerObserver, AlertObserver
from datetime import datetime


def load_events(filename):
    events = []
    with open(filename, "r") as f:
        for line in f:
            data = json.loads(line)
            etype = data.get("eventType")
            if etype == "OrderCreated":
                events.append(OrderCreatedEvent(**data))
            elif etype == "PaymentReceived":
                events.append(PaymentReceivedEvent(**data))
            elif etype == "ShippingScheduled":
                data["shippingDate"] = datetime.fromisoformat(data["shippingDate"].replace("Z", "+00:00"))
                events.append(ShippingScheduledEvent(**data))
            elif etype == "OrderCancelled":
                events.append(OrderCancelledEvent(**data))
            else:
                print(f"Unknown event type: {etype}")
    return events


def main():
    processor = EventProcessor()
    processor.register_observer(LoggerObserver())
    processor.register_observer(AlertObserver())

    events = load_events("events.txt")
    for ev in events:
        processor.process(ev)


if __name__ == "__main__":
    main()


# events.txt
{"eventId": "e1", "timestamp": "2025-07-29T10:00:00Z", "eventType": "OrderCreated", "orderId": "ORD001", "customerId": "CUST001", "items": [{"itemId": "P001", "qty": 2}], "totalAmount": 100.00}
{"eventId": "e2", "timestamp": "2025-07-29T10:05:00Z", "eventType": "PaymentReceived", "orderId": "ORD001", "amountPaid": 100.00}
{"eventId": "e3", "timestamp": "2025-07-29T10:10:00Z", "eventType": "ShippingScheduled", "orderId": "ORD001", "shippingDate": "2025-07-30T09:00:00Z"}
{"eventId": "e4", "timestamp": "2025-07-29T10:15:00Z", "eventType": "OrderCancelled", "orderId": "ORD002", "reason": "Customer request"}
