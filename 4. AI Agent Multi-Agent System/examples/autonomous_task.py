import sys
import os

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.agents.planning_agent import PlanningAgent
from src.agents.executor_agent import ExecutorAgent

def main():
    planner = PlanningAgent(role="Planner", goal="Create plans", backstory="...")
    executor = ExecutorAgent(role="Executor", goal="Execute plans", backstory="...")
    
    task = "Build a website"
    plan = planner.execute_task(task)
    print(f"Plan: {plan}")
    
    result = executor.execute_task(plan)
    print(f"Result: {result}")

if __name__ == "__main__":
    main()
