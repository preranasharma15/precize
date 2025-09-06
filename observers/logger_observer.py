from .base_observer import OrderObserver

class LoggerObserver(OrderObserver):
    def on_event_processed(self, order, event):
        print(f"[Logger] Processed {event.event_type} for Order {order.order_id}")
    def on_status_changed(self, order, old_status, new_status):
        print(f"[Logger] Order {order.order_id} status changed {old_status} -> {new_status}")
