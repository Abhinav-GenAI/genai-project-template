import numpy as np

class IndexBuilder:
    """Build optimized indices."""
    def build_flat_index(self, vectors: np.ndarray):
        # FAISS IndexFlatL2
        return None

    def build_ivf_index(self, vectors: np.ndarray, nlist: int = 100):
        # FAISS IndexIVFFlat
        return None
