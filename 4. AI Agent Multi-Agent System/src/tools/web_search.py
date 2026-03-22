from .base_tool import BaseTool

class WebSearchTool(BaseTool):
    name = "web_search"
    description = "Search the internet for information."

    def run(self, query: str) -> str:
        # Mock search
        return f"Search results for: {query}"
