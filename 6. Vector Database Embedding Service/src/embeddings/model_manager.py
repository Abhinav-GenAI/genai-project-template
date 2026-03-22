class ModelManager:
    """Manage multiple embedding models."""
    def __init__(self):
        self.models = {}

    def load_model(self, name: str):
        # Load and cache model
        pass

    def get_model(self, name: str):
        return self.models.get(name)
