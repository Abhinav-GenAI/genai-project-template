from .base_evaluator import BaseEvaluator

class AccuracyEvaluator(BaseEvaluator):
    def evaluate(self, prediction: str, reference: str, **kwargs):
        return {"accuracy": 1.0 if prediction.strip() == reference.strip() else 0.0}
