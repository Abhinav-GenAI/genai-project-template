from datasets import load_dataset

class DatasetLoader:
    def load(self, name: str):
        return load_dataset(name)
