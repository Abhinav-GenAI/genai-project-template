import unittest
from src.tools.calculator import CalculatorTool

class TestTools(unittest.TestCase):
    def test_calculator(self):
        tool = CalculatorTool()
        result = tool.run("2 + 2")
        self.assertEqual(result, "4")

if __name__ == '__main__':
    unittest.main()
