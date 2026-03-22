import numpy as np
from typing import Dict, Any

class VectorStore:
    """Persistent storage for vectors."""
    def __init__(self, path: str = "./data/vectors"):
        self.path = path

    def save(self, name: str, vectors: np.ndarray):
        np.save(f"{self.path}/{name}.npy", vectors)

    def load(self, name: str) -> np.ndarray:
        return np.load(f"{self.path}/{name}.npy")

    def delete(self, name: str):
        import os
        os.remove(f"{self.path}/{name}.npy")
