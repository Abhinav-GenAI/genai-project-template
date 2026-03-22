from typing import List
import numpy as np

class BatchProcessor:
    """Process embeddings in batches."""
    def __init__(self, batch_size: int = 32):
        self.batch_size = batch_size

    def process(self, texts: List[str], engine) -> np.ndarray:
        embeddings = []
        for i in range(0, len(texts), self.batch_size):
            batch = texts[i:i + self.batch_size]
            embeddings.append(engine.embed(batch))
        return np.vstack(embeddings)
