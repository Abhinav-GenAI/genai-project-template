from typing import Any, Dict
import json
import os
import hashlib

class Cache:
    def __init__(self, cache_dir: str):
        self.cache_dir = cache_dir
        os.makedirs(cache_dir, exist_ok=True)

    def _get_key(self, key: str) -> str:
        return hashlib.md5(key.encode()).hexdigest()

    def get(self, key: str) -> Any:
        hashed_key = self._get_key(key)
        file_path = os.path.join(self.cache_dir, f"{hashed_key}.json")
        if os.path.exists(file_path):
            with open(file_path, 'r') as f:
                return json.load(f)
        return None

    def set(self, key: str, value: Any):
        hashed_key = self._get_key(key)
        file_path = os.path.join(self.cache_dir, f"{hashed_key}.json")
        with open(file_path, 'w') as f:
            json.dump(value, f)
