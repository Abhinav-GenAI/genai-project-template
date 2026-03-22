from .base_tool import BaseTool

class CodeExecutorTool(BaseTool):
    name = "code_executor"
    description = "Execute Python code."

    def run(self, code: str) -> str:
        # WARNING: Executing arbitrary code is dangerous.
        # This is a mock implementation.
        return f"Executed code:\n{code}"
