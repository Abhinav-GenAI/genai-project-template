import torch
from transformers import GenerationConfig

class InferenceEngine:
    """
    Runs inference on fine-tuned models.
    """
    def __init__(self, model, tokenizer, device="cuda"):
        self.model = model
        self.tokenizer = tokenizer
        self.device = device
        self.model.to(device)

    def generate(self, prompt: str, **kwargs) -> str:
        """
        Generate text from prompt.
        """
        inputs = self.tokenizer(prompt, return_tensors="pt").to(self.device)
        
        with torch.no_grad():
            outputs = self.model.generate(
                **inputs,
                generation_config=GenerationConfig(**kwargs)
            )
            
        return self.tokenizer.decode(outputs[0], skip_special_tokens=True)
