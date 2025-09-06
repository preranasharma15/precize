from models.order import Order

class OrderStore:
    def __init__(self):
        self.store = {}
    def get(self, order_id): return self.store.get(order_id)
    def put(self, order: Order): self.store[order.order_id] = order
    def exists(self, order_id): return order_id in self.store
