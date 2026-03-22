from .base_agent import BaseAgent

class PlanningAgent(BaseAgent):
    """
    Agent responsible for breaking down tasks into subtasks.
    """
    def execute_task(self, task: str) -> str:
        # Mock planning
        return f"Planning Agent ({self.role}) created plan for: {task}"
