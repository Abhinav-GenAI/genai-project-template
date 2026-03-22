class StateMachine:
    """
    Manages conversation states (e.g., greeting, information gathering, closing).
    """
    def __init__(self):
        self.state = "idle"

    def transition(self, event: str):
        # Simple state transition logic
        if self.state == "idle" and event == "start":
            self.state = "active"
        elif self.state == "active" and event == "end":
            self.state = "idle"
