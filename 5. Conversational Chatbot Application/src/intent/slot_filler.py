from typing import Dict, Any

class SlotFiller:
    """
    Fills slots for structured conversations.
    """
    def __init__(self):
        self.slots: Dict[str, Any] = {}

    def fill_slot(self, key: str, value: Any):
        self.slots[key] = value

    def get_slots(self) -> Dict[str, Any]:
        return self.slots
