from typing import List
from .document_loader import Document

class TextSplitter:
    """
    Splits text into smaller chunks.
    """
    def __init__(self, chunk_size: int = 1000, chunk_overlap: int = 200):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

    def split_documents(self, documents: List[Document]) -> List[Document]:
        """
        Split a list of documents into chunks.
        """
        chunked_documents = []
        for doc in documents:
            chunks = self._split_text(doc.content)
            for i, chunk in enumerate(chunks):
                # Create a new document for each chunk, preserving metadata
                new_metadata = doc.metadata.copy()
                new_metadata['chunk_index'] = i
                chunked_documents.append(Document(chunk, new_metadata))
        return chunked_documents

    def _split_text(self, text: str) -> List[str]:
        """
        Split text into chunks with overlap.
        """
        if not text:
            return []
            
        chunks = []
        start = 0
        text_len = len(text)
        
        while start < text_len:
            end = start + self.chunk_size
            chunk = text[start:end]
            chunks.append(chunk)
            start += self.chunk_size - self.chunk_overlap
            
        return chunks
