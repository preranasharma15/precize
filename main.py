from services.order_store import OrderStore
from services.event_processor import EventProcessor
from services.event_ingestion import EventIngestionService
from observers.logger_observer import LoggerObserver
from observers.alert_observer import AlertObserver

if __name__ == "__main__":
    store = OrderStore()
    observers = [LoggerObserver(), AlertObserver()]
    processor = EventProcessor(store, observers)
    ingestion = EventIngestionService(processor, "events/events.txt")
    ingestion.run()
