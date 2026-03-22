import sys
import os

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.agents.react_agent import ReActAgent
from src.orchestration.orchestrator import Orchestrator

def main():
    # Initialize agents
    researcher = ReActAgent(role="Researcher", goal="Find info", backstory="...")
    writer = ReActAgent(role="Writer", goal="Write content", backstory="...")
    
    # Initialize orchestrator
    orchestrator = Orchestrator(agents=[researcher, writer])
    
    # Run task
    task = "Research AI trends and write a blog post."
    orchestrator.run(task)

if __name__ == "__main__":
    main()
