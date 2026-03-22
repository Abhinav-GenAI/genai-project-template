from typing import List
from .embedding_model import EmbeddingModel

class BatchProcessor:
    """
    Processes embeddings in batches to avoid API limits.
    """
    def __init__(self, embedding_model: EmbeddingModel, batch_size: int = 100):
        self.embedding_model = embedding_model
        self.batch_size = batch_size

    def process(self, texts: List[str]) -> List[List[float]]:
        """
        Generate embeddings for texts in batches.
        """
        embeddings = []
        for i in range(0, len(texts), self.batch_size):
            batch = texts[i:i + self.batch_size]
            batch_embeddings = self.embedding_model.embed_documents(batch)
            embeddings.extend(batch_embeddings)
        return embeddings
