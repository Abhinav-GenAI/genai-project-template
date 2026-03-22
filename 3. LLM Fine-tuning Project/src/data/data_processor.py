from typing import Dict, Any
from transformers import PreTrainedTokenizer

class DataProcessor:
    """
    Preprocesses data for training.
    """
    def __init__(self, tokenizer: PreTrainedTokenizer, max_length: int = 512):
        self.tokenizer = tokenizer
        self.max_length = max_length

    def process_function(self, examples: Dict[str, Any]) -> Dict[str, Any]:
        """
        Tokenize and format examples.
        """
        # Assuming 'text' column exists
        return self.tokenizer(
            examples["text"],
            padding="max_length",
            truncation=True,
            max_length=self.max_length
        )
