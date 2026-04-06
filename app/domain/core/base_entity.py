from typing import List

class BaseEntity:
    def __init__(self):
        self._events: List = []

    def _add_event(self, event):
        self._events.append(event)

    def pull_events(self) -> List:
        """Return all events and clear the internal list."""
        events = self._events.copy()
        self._events.clear()
        return events