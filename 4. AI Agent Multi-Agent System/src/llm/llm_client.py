import os

class LLMClient:
    """
    Client for interacting with LLMs.
    """
    def __init__(self, provider: str = "openai", model: str = "gpt-4"):
        self.provider = provider
        self.model = model
        self.api_key = os.getenv("OPENAI_API_KEY")

    def generate(self, prompt: str) -> str:
        """
        Generate text from prompt.
        """
        # Mock generation
        return f"LLM response to: {prompt}"
