from typing import List, Dict

class Evaluator:
    """
    Evaluates RAG pipeline performance.
    """
    def compute_metrics(self, predictions: List[str], ground_truth: List[str]) -> Dict[str, float]:
        """
        Compute metrics like BLEU, ROUGE, etc.
        """
        # Mock implementation
        return {
            "bleu": 0.85,
            "rouge": 0.9,
            "faithfulness": 0.95
        }
