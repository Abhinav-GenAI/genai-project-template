from .base_evaluator import BaseEvaluator

class BiasEvaluator(BaseEvaluator):
    def evaluate(self, prediction: str, reference: str = None, **kwargs):
        return {"bias_score": 0.10, "has_bias": False}
