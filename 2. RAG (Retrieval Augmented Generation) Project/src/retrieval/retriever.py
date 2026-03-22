from typing import List, Dict, Any
from ..vector_store.base_store import BaseVectorStore
from ..embeddings.embedding_model import EmbeddingModel

class Retriever:
    """
    Retrieves relevant documents using vector search.
    """
    def __init__(self, vector_store: BaseVectorStore, embedding_model: EmbeddingModel):
        self.vector_store = vector_store
        self.embedding_model = embedding_model

    def retrieve(self, query: str, k: int = 5) -> List[Dict[str, Any]]:
        """
        Retrieve top-k relevant documents for a query.
        """
        query_embedding = self.embedding_model.embed_query(query)
        results = self.vector_store.search(query_embedding, k=k)
        return results
