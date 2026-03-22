from typing import List
import os

class EmbeddingModel:
    """
    Wrapper for embedding models (e.g., OpenAI, HuggingFace).
    """
    def __init__(self, provider: str = "openai", model: str = "text-embedding-3-small"):
        self.provider = provider
        self.model = model
        self.api_key = os.getenv("OPENAI_API_KEY")

    def embed_documents(self, texts: List[str]) -> List[List[float]]:
        """
        Generate embeddings for a list of texts.
        """
        if self.provider == "openai":
            return self._embed_openai(texts)
        else:
            raise ValueError(f"Unsupported provider: {self.provider}")

    def embed_query(self, text: str) -> List[float]:
        """
        Generate embedding for a single query text.
        """
        return self.embed_documents([text])[0]

    def _embed_openai(self, texts: List[str]) -> List[List[float]]:
        # Mock implementation
        # In reality: client.embeddings.create(input=texts, model=self.model)
        return [[0.1] * 1536 for _ in texts]
