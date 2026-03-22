import unittest
from src.embeddings.embedding_engine import EmbeddingEngine

class TestEmbeddings(unittest.TestCase):
    def test_embedding_generation(self):
        engine = EmbeddingEngine("all-MiniLM-L6-v2")
        embeddings = engine.embed(["hello world"])
        self.assertEqual(embeddings.shape, (1, 384))

if __name__ == '__main__':
    unittest.main()
