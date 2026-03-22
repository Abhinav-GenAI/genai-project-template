from transformers import TrainerCallback

class LoggingCallback(TrainerCallback):
    """
    Custom callback for logging training metrics.
    """
    def on_log(self, args, state, control, logs=None, **kwargs):
        if logs:
            print(f"Step {state.global_step}: {logs}")
