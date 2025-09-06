from eventsystem.order_created import OrderCreatedEvent
from eventsystem.payment_recieved import PaymentReceivedEvent
from eventsystem.shipping_scheduled import ShippingScheduledEvent
from eventsystem.order_cancelled import OrderCancelledEvent
from models.order import Order
from models.order_status import OrderStatus

class EventProcessor:
    def __init__(self, store, observers):
        self.store = store
        self.observers = observers

    def process(self, event):
        if isinstance(event, OrderCreatedEvent): self._handle_order_created(event)
        elif isinstance(event, PaymentReceivedEvent): self._handle_payment(event)
        elif isinstance(event, ShippingScheduledEvent): self._handle_shipping(event)
        elif isinstance(event, OrderCancelledEvent): self._handle_cancel(event)
        else: print(f"Unknown event {event}")

    def _handle_order_created(self, e):
        if self.store.exists(e.order_id): return
        order = Order(e.order_id, e.customer_id, e.items, e.total_amount)
        order.add_event(f"OrderCreated:{e.event_id}")
        self.store.put(order)
        self._notify(order, e, None, order.status)

    def _handle_payment(self, e):
        order = self.store.get(e.order_id)
        if not order: return
        order.add_event(f"PaymentReceived:{e.event_id}")
        old = order.status
        if e.amount_paid >= order.total_amount: order.status = OrderStatus.PAID
        elif 0 < e.amount_paid < order.total_amount: order.status = OrderStatus.PARTIALLY_PAID
        self.store.put(order)
        self._notify(order, e, old, order.status)

    def _handle_shipping(self, e):
        order = self.store.get(e.order_id)
        if not order: return
        old = order.status
        order.add_event(f"ShippingScheduled:{e.event_id}")
        order.status = OrderStatus.SHIPPED
        self.store.put(order)
        self._notify(order, e, old, order.status)

    def _handle_cancel(self, e):
        order = self.store.get(e.order_id)
        if not order: return
        old = order.status
        order.add_event(f"OrderCancelled:{e.event_id}:{e.reason}")
        order.status = OrderStatus.CANCELLED
        self.store.put(order)
        self._notify(order, e, old, order.status)

    def _notify(self, order, event, old_status, new_status):
        for obs in self.observers:
            obs.on_event_processed(order, event)
            if old_status != new_status:
                obs.on_status_changed(order, str(old_status), str(new_status))
