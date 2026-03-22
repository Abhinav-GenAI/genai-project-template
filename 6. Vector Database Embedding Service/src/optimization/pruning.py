import numpy as np

class VectorPruner:
    """Prune less important dimensions."""
    def prune(self, vectors: np.ndarray, keep_ratio: float = 0.8) -> np.ndarray:
        # Identify and remove less important dimensions
        # Mock: keep first 80%
        keep_dim = int(vectors.shape[1] * keep_ratio)
        return vectors[:, :keep_dim]
