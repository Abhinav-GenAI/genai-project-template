import unittest
from src.orchestration.orchestrator import Orchestrator

class TestOrchestration(unittest.TestCase):
    def test_orchestrator(self):
        orchestrator = Orchestrator([])
        self.assertIsNotNone(orchestrator)

if __name__ == '__main__':
    unittest.main()
