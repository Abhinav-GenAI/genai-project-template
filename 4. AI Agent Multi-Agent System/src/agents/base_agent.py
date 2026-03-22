from typing import List, Dict, Any, Optional
from abc import ABC, abstractmethod

class BaseAgent(ABC):
    """
    Abstract base class for all agents.
    """
    def __init__(self, role: str, goal: str, backstory: str, tools: List[Any] = None, llm: Any = None):
        self.role = role
        self.goal = goal
        self.backstory = backstory
        self.tools = tools or []
        self.llm = llm

    @abstractmethod
    def execute_task(self, task: str) -> str:
        """
        Execute a given task.
        """
        pass
