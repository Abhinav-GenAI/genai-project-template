import os
from typing import List, Dict

class ChatClient:
    """
    Client for interacting with LLMs for chat.
    """
    def __init__(self, provider: str = "openai", model: str = "gpt-4"):
        self.provider = provider
        self.model = model
        self.api_key = os.getenv("OPENAI_API_KEY")

    def generate_response(self, messages: List[Dict[str, str]]) -> str:
        """
        Generate a response based on conversation history.
        """
        # Mock generation
        return "This is a mock response from the chatbot."
