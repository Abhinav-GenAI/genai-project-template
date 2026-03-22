class PromptTemplates:
    """
    Collection of prompt templates.
    """
    SYSTEM_PROMPT = "You are a helpful assistant."
    
    @staticmethod
    def get_system_prompt():
        return PromptTemplates.SYSTEM_PROMPT
