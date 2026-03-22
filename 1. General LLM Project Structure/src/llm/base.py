from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional, Union

class BaseLLMClient(ABC):
    """
    Abstract base class for LLM clients.
    
    This class defines the interface that all LLM clients must implement.
    It ensures consistency across different providers (e.g., OpenAI, Anthropic).
    """

    def __init__(self, api_key: str, model: str, **kwargs):
        """
        Initialize the LLM client.

        Args:
            api_key (str): The API key for the provider.
            model (str): The specific model identifier (e.g., 'gpt-4', 'claude-3-opus').
            **kwargs: Additional configuration parameters (e.g., temperature, max_tokens).
        """
        self.api_key = api_key
        self.model = model
        self.config = kwargs

    @abstractmethod
    def generate(self, prompt: str, **kwargs) -> str:
        """
        Generate text based on a prompt.

        Args:
            prompt (str): The input prompt for the model.
            **kwargs: Override default configuration for this specific call.

        Returns:
            str: The generated text response.
        """
        pass

    @abstractmethod
    async def generate_async(self, prompt: str, **kwargs) -> str:
        """
        Asynchronously generate text based on a prompt.

        Args:
            prompt (str): The input prompt for the model.
            **kwargs: Override default configuration for this specific call.

        Returns:
            str: The generated text response.
        """
        pass

