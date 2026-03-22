import re

class Preprocessor:
    """
    Cleans and preprocesses text before chunking.
    """
    @staticmethod
    def clean_text(text: str) -> str:
        """
        Remove extra whitespace, special characters, etc.
        """
        # Remove multiple newlines
        text = re.sub(r'\n+', '\n', text)
        # Remove multiple spaces
        text = re.sub(r'\s+', ' ', text)
        return text.strip()

    @staticmethod
    def normalize_text(text: str) -> str:
        """
        Normalize text (e.g., lowercase).
        """
        return text.lower()
