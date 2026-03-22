from .base_tool import BaseTool
import requests

class APICallerTool(BaseTool):
    name = "api_caller"
    description = "Call external APIs."

    def run(self, url: str) -> str:
        # Mock API call
        return f"Called API: {url}"
