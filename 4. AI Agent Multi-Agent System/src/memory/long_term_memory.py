from typing import List, Dict, Any

class LongTermMemory:
    """
    Stores persistent information (e.g., using a database).
    """
    def __init__(self, db_path: str = "./data/memories"):
        self.db_path = db_path

    def save(self, key: str, value: Any):
        # Mock save
        pass

    def retrieve(self, key: str) -> Any:
        # Mock retrieve
        return None
