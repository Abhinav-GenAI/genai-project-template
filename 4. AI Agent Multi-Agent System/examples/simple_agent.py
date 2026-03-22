import sys
import os

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.agents.react_agent import ReActAgent
from src.tools.calculator import CalculatorTool

def main():
    # Initialize tools
    calc_tool = CalculatorTool()
    
    # Initialize agent
    agent = ReActAgent(
        role="Mathematician",
        goal="Solve math problems",
        backstory="You love numbers.",
        tools=[calc_tool]
    )
    
    # Execute task
    task = "Calculate 2 + 2 * 10"
    result = agent.execute_task(task)
    print(result)

if __name__ == "__main__":
    main()
