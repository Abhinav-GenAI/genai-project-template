import unittest
from src.agents.react_agent import ReActAgent

class TestAgents(unittest.TestCase):
    def test_react_agent(self):
        agent = ReActAgent("Test", "Test", "Test")
        self.assertIsNotNone(agent)

if __name__ == '__main__':
    unittest.main()
