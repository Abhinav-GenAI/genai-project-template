import mlflow

class ExperimentTracker:
    """
    Tracks experiments using MLflow.
    """
    def __init__(self, experiment_name: str):
        mlflow.set_experiment(experiment_name)

    def log_params(self, params):
        mlflow.log_params(params)

    def log_metrics(self, metrics, step=None):
        mlflow.log_metrics(metrics, step=step)
