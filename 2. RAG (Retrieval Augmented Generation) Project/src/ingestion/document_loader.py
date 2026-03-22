from typing import List, Dict, Any
import os
from pathlib import Path

class Document:
    """Represents a loaded document."""
    def __init__(self, content: str, metadata: Dict[str, Any]):
        self.content = content
        self.metadata = metadata

class DocumentLoader:
    """
    Loads documents from various sources.
    
    Supported formats: .txt, .md
    """
    def __init__(self, directory_path: str):
        self.directory_path = directory_path

    def load(self) -> List[Document]:
        """
        Load all supported documents from the directory.
        
        Returns:
            List[Document]: A list of loaded documents.
        """
        documents = []
        path = Path(self.directory_path)
        
        if not path.exists():
            raise FileNotFoundError(f"Directory not found: {self.directory_path}")

        for file_path in path.glob("**/*"):
            if file_path.is_file():
                if file_path.suffix in ['.txt', '.md']:
                    documents.append(self._load_text_file(file_path))
                # Add more loaders here (e.g., PDF, CSV)
        
        return documents

    def _load_text_file(self, file_path: Path) -> Document:
        """Load a simple text file."""
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        metadata = {
            "source": str(file_path),
            "filename": file_path.name,
            "extension": file_path.suffix
        }
        return Document(content, metadata)
