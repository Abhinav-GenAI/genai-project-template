from typing import List, Dict, Any

class VectorMemory:
    """
    Stores embeddings for semantic search.
    """
    def __init__(self):
        self.vectors = []

    def add(self, text: str, embedding: List[float]):
        self.vectors.append({"text": text, "embedding": embedding})

    def search(self, query_embedding: List[float], k: int = 5) -> List[Dict[str, Any]]:
        # Mock vector search
        return []
