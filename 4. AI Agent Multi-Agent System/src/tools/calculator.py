from .base_tool import BaseTool

class CalculatorTool(BaseTool):
    name = "calculator"
    description = "Perform mathematical calculations."

    def run(self, expression: str) -> str:
        try:
            return str(eval(expression))
        except Exception as e:
            return f"Error: {str(e)}"
