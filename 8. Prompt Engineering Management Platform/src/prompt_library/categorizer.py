class Categorizer:
    """Categorize prompts by task type."""
    def categorize(self, prompt: str):
        if "?" in prompt:
            return "question_answering"
        return "general"
