class IntentClassifier:
    """
    Classifies user intent from message.
    """
    def classify(self, message: str) -> str:
        # Mock classification
        if "?" in message:
            return "question"
        return "statement"
