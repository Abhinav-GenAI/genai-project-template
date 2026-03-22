from typing import List
from .inference_engine import InferenceEngine

class BatchInference:
    """
    Runs inference in batches.
    """
    def __init__(self, engine: InferenceEngine, batch_size: int = 8):
        self.engine = engine
        self.batch_size = batch_size

    def generate_batch(self, prompts: List[str]) -> List[str]:
        """
        Generate text for a batch of prompts.
        """
        # Simplified implementation
        return [self.engine.generate(p) for p in prompts]
