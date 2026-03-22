from typing import Dict, Any

class UserProfile:
    """
    Stores user profile information.
    """
    def __init__(self):
        self.profiles: Dict[str, Dict[str, Any]] = {}

    def set_profile(self, user_id: str, data: Dict[str, Any]):
        self.profiles[user_id] = data

    def get_profile(self, user_id: str) -> Dict[str, Any]:
        return self.profiles.get(user_id, {})
