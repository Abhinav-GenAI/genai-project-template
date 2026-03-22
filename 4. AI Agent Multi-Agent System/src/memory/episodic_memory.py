from typing import List, Dict, Any

class EpisodicMemory:
    """
    Stores past experiences and episodes.
    """
    def __init__(self):
        self.episodes = []

    def add_episode(self, episode: Dict[str, Any]):
        self.episodes.append(episode)

    def search(self, query: str) -> List[Dict[str, Any]]:
        # Mock search
        return []
