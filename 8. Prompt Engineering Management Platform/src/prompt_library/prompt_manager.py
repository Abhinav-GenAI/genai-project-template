from typing import Dict, List, Any
from datetime import datetime

class PromptManager:
    """Manage prompts with CRUD operations."""
    def __init__(self):
        self.prompts = {}

    def create(self, name: str, template: str, metadata: Dict = None):
        self.prompts[name] = {
            "template": template,
            "metadata": metadata or {},
            "created_at": datetime.now(),
            "version": 1
        }
        return self.prompts[name]

    def get(self, name: str):
        return self.prompts.get(name)

    def update(self, name: str, template: str = None, metadata: Dict = None):
        if name in self.prompts:
            if template:
                self.prompts[name]["template"] = template
                self.prompts[name]["version"] += 1
            if metadata:
                self.prompts[name]["metadata"].update(metadata)
        return self.prompts.get(name)

    def delete(self, name: str):
        return self.prompts.pop(name, None)

    def list_all(self) -> List[str]:
        return list(self.prompts.keys())
