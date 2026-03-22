from abc import ABC, abstractmethod
from typing import Dict, Any

class BaseEvaluator(ABC):
    """Base class for all evaluators."""
    def __init__(self, name: str):
        self.name = name

    @abstractmethod
    def evaluate(self, prediction: str, reference: str, **kwargs) -> Dict[str, Any]:
        """Evaluate a prediction against a reference."""
        pass
