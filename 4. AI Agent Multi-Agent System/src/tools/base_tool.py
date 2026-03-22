from abc import ABC, abstractmethod

class BaseTool(ABC):
    """
    Abstract base class for tools.
    """
    name: str
    description: str

    @abstractmethod
    def run(self, input_data: str) -> str:
        """
        Run the tool.
        """
        pass
