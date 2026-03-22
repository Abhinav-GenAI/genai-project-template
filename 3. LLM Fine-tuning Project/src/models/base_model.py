from transformers import AutoModelForCausalLM
import torch

class BaseModel:
    """
    Wrapper for loading base models.
    """
    def __init__(self, model_name: str, quantization_config=None):
        self.model_name = model_name
        self.quantization_config = quantization_config

    def load(self):
        """
        Load the model with optional quantization.
        """
        return AutoModelForCausalLM.from_pretrained(
            self.model_name,
            quantization_config=self.quantization_config,
            device_map="auto",
            trust_remote_code=True
        )
