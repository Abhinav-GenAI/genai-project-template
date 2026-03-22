import html

class Sanitizer:
    @staticmethod
    def sanitize_input(text: str) -> str:
        """Remove potentially harmful content."""
        return html.escape(text.strip())
