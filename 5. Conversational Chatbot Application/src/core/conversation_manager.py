from typing import List, Dict, Any
from ..memory.conversation_history import ConversationHistory
from ..llm.chat_client import ChatClient

class ConversationManager:
    """
    Manages the flow of a conversation.
    """
    def __init__(self, history: ConversationHistory, client: ChatClient):
        self.history = history
        self.client = client

    def process_message(self, user_id: str, message: str) -> str:
        """
        Process a user message and generate a response.
        """
        # 1. Add user message to history
        self.history.add_message(user_id, "user", message)
        
        # 2. Get conversation context
        context = self.history.get_history(user_id)
        
        # 3. Generate response
        response = self.client.generate_response(context)
        
        # 4. Add assistant response to history
        self.history.add_message(user_id, "assistant", response)
        
        return response
