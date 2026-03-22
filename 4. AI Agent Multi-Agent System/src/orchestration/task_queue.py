from collections import deque

class TaskQueue:
    """
    Manages a queue of tasks.
    """
    def __init__(self):
        self.queue = deque()

    def add(self, task: str):
        self.queue.append(task)

    def pop(self) -> str:
        if self.queue:
            return self.queue.popleft()
        return None
