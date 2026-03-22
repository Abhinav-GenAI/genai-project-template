from datasets import load_dataset
from typing import Dict, Any

class DatasetLoader:
    """
    Loads datasets for fine-tuning.
    """
    def __init__(self, dataset_name: str, split: str = "train"):
        self.dataset_name = dataset_name
        self.split = split

    def load(self) -> Any:
        """
        Load the dataset from HuggingFace Hub or local path.
        """
        print(f"Loading dataset {self.dataset_name}...")
        return load_dataset(self.dataset_name, split=self.split)
