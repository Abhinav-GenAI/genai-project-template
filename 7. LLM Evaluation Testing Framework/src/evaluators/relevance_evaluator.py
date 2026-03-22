from .base_evaluator import BaseEvaluator

class RelevanceEvaluator(BaseEvaluator):
    def evaluate(self, prediction: str, reference: str, **kwargs):
        return {"relevance_score": 0.90}
