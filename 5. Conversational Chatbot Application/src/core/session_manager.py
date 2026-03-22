import uuid
from typing import Dict

class SessionManager:
    """
    Manages user sessions.
    """
    def __init__(self):
        self.sessions: Dict[str, Dict] = {}

    def create_session(self, user_id: str) -> str:
        session_id = str(uuid.uuid4())
        self.sessions[session_id] = {"user_id": user_id, "active": True}
        return session_id

    def get_session(self, session_id: str):
        return self.sessions.get(session_id)
