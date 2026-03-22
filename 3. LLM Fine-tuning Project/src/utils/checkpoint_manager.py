import os
import shutil

class CheckpointManager:
    """
    Manages model checkpoints.
    """
    def __init__(self, checkpoint_dir: str):
        self.checkpoint_dir = checkpoint_dir
        os.makedirs(checkpoint_dir, exist_ok=True)

    def save(self, model, tokenizer, name: str):
        """
        Save model and tokenizer.
        """
        path = os.path.join(self.checkpoint_dir, name)
        model.save_pretrained(path)
        tokenizer.save_pretrained(path)

    def load(self, name: str):
        """
        Load model and tokenizer.
        """
        # Logic to load from path
        pass
