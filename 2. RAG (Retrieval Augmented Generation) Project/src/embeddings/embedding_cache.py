import json
import os
import hashlib
from typing import List, Optional

class EmbeddingCache:
    """
    Caches embeddings to save costs and time.
    """
    def __init__(self, cache_dir: str = "./data/embeddings"):
        self.cache_dir = cache_dir
        os.makedirs(cache_dir, exist_ok=True)

    def get(self, text: str) -> Optional[List[float]]:
        """Retrieve embedding from cache."""
        key = self._hash_text(text)
        path = os.path.join(self.cache_dir, f"{key}.json")
        if os.path.exists(path):
            with open(path, 'r') as f:
                return json.load(f)
        return None

    def set(self, text: str, embedding: List[float]):
        """Save embedding to cache."""
        key = self._hash_text(text)
        path = os.path.join(self.cache_dir, f"{key}.json")
        with open(path, 'w') as f:
            json.dump(embedding, f)

    def _hash_text(self, text: str) -> str:
        return hashlib.md5(text.encode()).hexdigest()
