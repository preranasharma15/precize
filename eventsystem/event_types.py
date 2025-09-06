from enum import Enum

class EventType(str, Enum):
    OrderCreated = "OrderCreated"
    PaymentReceived = "PaymentReceived"
    ShippingScheduled = "ShippingScheduled"
    OrderCancelled = "OrderCancelled"
