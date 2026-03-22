import sys
import os

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.ingestion.document_loader import DocumentLoader
from src.ingestion.text_splitter import TextSplitter
# Import other necessary modules

def main():
    print("Indexing documents...")
    # 1. Load documents
    loader = DocumentLoader("./data/raw")
    # docs = loader.load()
    
    # 2. Split documents
    splitter = TextSplitter()
    # chunks = splitter.split_documents(docs)
    
    # 3. Embed and store
    # ...
    print("Indexing complete.")

if __name__ == "__main__":
    main()
