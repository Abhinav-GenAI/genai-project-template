import tiktoken

class TokenCounter:
    def __init__(self, model_name: str = "gpt-4"):
        self.encoding = tiktoken.encoding_for_model(model_name)

    def count(self, text: str) -> int:
        return len(self.encoding.encode(text))
