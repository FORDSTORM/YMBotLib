from typing import Any, Dict


class BaseEvent:
    """
    Базовый класс для всех событий.
    """
    def __init__(self, name: str, data: Dict[str, Any] = None):
        self.name = name
        self.data = data or {}

    def __repr__(self):
        return f"<Event {self.name}: {self.data}>"
