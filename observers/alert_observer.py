from .base_observer import OrderObserver

class AlertObserver(OrderObserver):
    def on_event_processed(self, order, event): ...
    def on_status_changed(self, order, old_status, new_status):
        if new_status in ("CANCELLED", "SHIPPED"):
            print(f"[ALERT] Order {order.order_id} critical status: {new_status}")
