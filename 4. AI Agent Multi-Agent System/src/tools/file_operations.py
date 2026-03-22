from .base_tool import BaseTool
import os

class FileOperationsTool(BaseTool):
    name = "file_ops"
    description = "Read and write files."

    def run(self, command: str) -> str:
        # Mock file ops
        return f"Performed file operation: {command}"
