from typing import List, Dict, Any

class ShortTermMemory:
    """
    Stores recent interactions and context.
    """
    def __init__(self):
        self.messages = []

    def add(self, message: Dict[str, Any]):
        self.messages.append(message)

    def get(self) -> List[Dict[str, Any]]:
        return self.messages

    def clear(self):
        self.messages = []
