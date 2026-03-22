class IVFIndex:
    """Inverted File index for large-scale search."""
    def __init__(self, dimension: int, nlist: int = 100):
        self.dimension = dimension
        self.nlist = nlist

    def train(self, vectors):
        pass

    def add(self, vectors):
        pass

    def search(self, query, k=10):
        pass
