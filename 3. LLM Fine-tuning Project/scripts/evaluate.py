import sys
import os

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.evaluation.evaluator import Evaluator

def main():
    print("Starting evaluation...")
    # 1. Load model and tokenizer
    # 2. Load dataset
    # 3. Evaluate
    print("Evaluation complete.")

if __name__ == "__main__":
    main()
