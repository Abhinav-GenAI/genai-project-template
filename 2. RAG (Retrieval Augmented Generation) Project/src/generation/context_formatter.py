from typing import List, Dict, Any

class ContextFormatter:
    """
    Formats retrieved documents into a context string.
    """
    def format(self, documents: List[Dict[str, Any]]) -> str:
        """
        Format documents for inclusion in the prompt.
        """
        formatted_docs = []
        for i, doc in enumerate(documents):
            formatted_docs.append(f"Document {i+1}:\n{doc['content']}")
        return "\n\n".join(formatted_docs)
