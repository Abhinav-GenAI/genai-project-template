def count_tokens(text: str, model: str = "gpt-4") -> int:
    """Estimate token count for a given text."""
    # Mock implementation - roughly 4 chars per token
    return len(text) // 4

def sanitize_prompt(prompt: str) -> str:
    """Clean and sanitize prompt text."""
    return prompt.strip()
