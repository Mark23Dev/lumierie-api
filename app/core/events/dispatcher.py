from typing import Callable, Dict, List, Type

class EventDispatcher:
    def __init__(self):
        self._handlers: Dict[Type, List[Callable]] = {}

    def register(self, event_type: Type, handler: Callable):
        if event_type not in self._handlers:
            self._handlers[event_type] = []
        self._handlers[event_type].append(handler)

    def dispatch(self, event):
        for handler in self._handlers.get(type(event), []):
            handler(event)