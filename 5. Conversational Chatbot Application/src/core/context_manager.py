from typing import Dict, Any

class ContextManager:
    """
    Manages context for the conversation (e.g., current topic, user intent).
    """
    def __init__(self):
        self.context: Dict[str, Any] = {}

    def update_context(self, key: str, value: Any):
        self.context[key] = value

    def get_context(self, key: str) -> Any:
        return self.context.get(key)
