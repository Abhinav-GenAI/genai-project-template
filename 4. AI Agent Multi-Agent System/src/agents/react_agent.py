from .base_agent import BaseAgent

class ReActAgent(BaseAgent):
    """
    Agent that uses the ReAct (Reasoning + Acting) framework.
    """
    def execute_task(self, task: str) -> str:
        """
        Execute task using ReAct loop.
        """
        # Mock ReAct loop
        # 1. Thought
        # 2. Action
        # 3. Observation
        return f"ReAct Agent ({self.role}) completed task: {task}"
