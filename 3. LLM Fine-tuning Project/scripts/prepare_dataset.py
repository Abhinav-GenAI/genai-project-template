import sys
import os

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.data.dataset_loader import DatasetLoader
from src.data.data_processor import DataProcessor
from src.data.tokenizer_utils import load_tokenizer

def main():
    print("Preparing dataset...")
    # 1. Load dataset
    # 2. Load tokenizer
    # 3. Process data
    # 4. Save processed data
    print("Dataset prepared.")

if __name__ == "__main__":
    main()
