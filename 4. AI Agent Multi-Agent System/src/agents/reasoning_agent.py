from .base_agent import BaseAgent

class ReasoningAgent(BaseAgent):
    """
    Agent focused on complex reasoning and deduction.
    """
    def execute_task(self, task: str) -> str:
        # Mock reasoning process
        return f"Reasoning Agent ({self.role}) analyzed task: {task}"
