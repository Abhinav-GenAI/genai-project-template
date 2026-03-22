from sqlalchemy.orm import Session
from . import models

class ConversationRepository:
    """
    Repository for conversation data.
    """
    def __init__(self, db: Session):
        self.db = db

    def save_message(self, user_id: str, session_id: str, message: str, role: str):
        db_message = models.Conversation(
            user_id=user_id,
            session_id=session_id,
            message=message,
            role=role
        )
        self.db.add(db_message)
        self.db.commit()
