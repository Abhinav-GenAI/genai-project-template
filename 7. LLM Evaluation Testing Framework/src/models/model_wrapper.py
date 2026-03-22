class ModelWrapper:
    def __init__(self, model_name: str):
        self.model_name = model_name

    def generate(self, prompt: str):
        return f"Response to: {prompt}"
