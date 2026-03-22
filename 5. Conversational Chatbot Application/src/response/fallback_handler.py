class FallbackHandler:
    """
    Handles cases when the bot cannot understand or answer.
    """
    def get_fallback_response(self) -> str:
        return "I'm sorry, I didn't understand that. Could you please rephrase?"
