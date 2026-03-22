from typing import List
import numpy as np

class EmbeddingEngine:
    """Generate embeddings for text."""
    def __init__(self, model_name: str):
        self.model_name = model_name
        # self.model = SentenceTransformer(model_name)

    def embed(self, texts: List[str]) -> np.ndarray:
        """Generate embeddings."""
        # return self.model.encode(texts)
        return np.random.rand(len(texts), 384)  # Mock
