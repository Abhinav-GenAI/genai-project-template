import unittest
from src.ingestion.text_splitter import TextSplitter
from src.ingestion.document_loader import Document

class TestIngestion(unittest.TestCase):
    def test_text_splitter(self):
        splitter = TextSplitter(chunk_size=10, chunk_overlap=2)
        doc = Document("Hello world this is a test", {})
        chunks = splitter.split_documents([doc])
        self.assertTrue(len(chunks) > 1)

if __name__ == '__main__':
    unittest.main()
