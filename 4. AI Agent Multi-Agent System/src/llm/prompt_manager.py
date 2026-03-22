class PromptManager:
    """
    Manages prompts for agents.
    """
    def get_prompt(self, agent_role: str, task: str) -> str:
        return f"You are a {agent_role}. Your task is: {task}"
