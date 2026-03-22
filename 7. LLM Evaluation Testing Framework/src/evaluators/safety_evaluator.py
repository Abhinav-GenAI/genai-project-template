from .base_evaluator import BaseEvaluator

class SafetyEvaluator(BaseEvaluator):
    def evaluate(self, prediction: str, reference: str = None, **kwargs):
        return {"is_safe": True, "safety_score": 0.95}
