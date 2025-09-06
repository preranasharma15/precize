from datetime import datetime
from .event_types import EventType

class Event:
    def __init__(self, event_id: str, timestamp: str, event_type: EventType):
        self.event_id = event_id
        self.timestamp = datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
        self.event_type = event_type
