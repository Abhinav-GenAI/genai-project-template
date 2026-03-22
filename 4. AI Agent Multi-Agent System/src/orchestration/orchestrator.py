from typing import List
from ..agents.base_agent import BaseAgent

class Orchestrator:
    """
    Manages the workflow and interaction between agents.
    """
    def __init__(self, agents: List[BaseAgent]):
        self.agents = {agent.role: agent for agent in agents}

    def run(self, task: str):
        """
        Execute the main task by coordinating agents.
        """
        print(f"Orchestrator received task: {task}")
        # Simple sequential execution for now
        for role, agent in self.agents.items():
            print(f"Delegating to {role}...")
            result = agent.execute_task(task)
            print(f"Result from {role}: {result}")
        return "Task completed."
