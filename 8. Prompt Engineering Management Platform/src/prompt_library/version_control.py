class VersionControl:
    """Git-like versioning for prompts."""
    def __init__(self):
        self.versions = {}

    def commit(self, prompt_id: str, content: str, message: str):
        if prompt_id not in self.versions:
            self.versions[prompt_id] = []
        version_num = len(self.versions[prompt_id]) + 1
        self.versions[prompt_id].append({
            "version": version_num,
            "content": content,
            "message": message
        })
        return version_num

    def get_version(self, prompt_id: str, version: int):
        return self.versions.get(prompt_id, [])[version - 1] if version <= len(self.versions.get(prompt_id, [])) else None
