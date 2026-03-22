import json
from typing import Dict, Any

class MetadataStore:
    """Store metadata for vectors."""
    def __init__(self, path: str = "./data/metadata"):
        self.path = path

    def save(self, vector_id: str, metadata: Dict[str, Any]):
        with open(f"{self.path}/{vector_id}.json", 'w') as f:
            json.dump(metadata, f)

    def load(self, vector_id: str) -> Dict[str, Any]:
        with open(f"{self.path}/{vector_id}.json", 'r') as f:
            return json.load(f)
