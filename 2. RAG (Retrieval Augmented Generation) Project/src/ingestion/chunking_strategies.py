from typing import List

class ChunkingStrategy:
    """Base class for chunking strategies."""
    def chunk(self, text: str) -> List[str]:
        raise NotImplementedError

class RecursiveCharacterChunking(ChunkingStrategy):
    """
    Splits text based on a list of separators (e.g., paragraphs, newlines).
    """
    def __init__(self, chunk_size: int, chunk_overlap: int, separators: List[str] = None):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.separators = separators or ["\n\n", "\n", " ", ""]

    def chunk(self, text: str) -> List[str]:
        # Simplified implementation for scaffolding
        # In a real scenario, this would recursively try separators
        return [text[i:i+self.chunk_size] for i in range(0, len(text), self.chunk_size - self.chunk_overlap)]

class SemanticChunking(ChunkingStrategy):
    """
    Splits text based on semantic similarity (requires an embedding model).
    """
    def chunk(self, text: str) -> List[str]:
        # Placeholder for semantic chunking logic
        return [text]
