from typing import List, Dict
from datetime import datetime

class ConversationHistory:
    """
    Stores conversation history for users.
    """
    def __init__(self):
        self.conversations: Dict[str, List[Dict]] = {}

    def add_message(self, user_id: str, role: str, content: str):
        if user_id not in self.conversations:
            self.conversations[user_id] = []
        
        self.conversations[user_id].append({
            "role": role,
            "content": content,
            "timestamp": datetime.now().isoformat()
        })

    def get_history(self, user_id: str, limit: int = 10) -> List[Dict]:
        history = self.conversations.get(user_id, [])
        return history[-limit:]

    def clear_history(self, user_id: str):
        if user_id in self.conversations:
            self.conversations[user_id] = []
