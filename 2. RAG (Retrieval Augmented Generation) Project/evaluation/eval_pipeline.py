from .eval_metrics import Evaluator
import json

def run_evaluation(pipeline, ground_truth_path: str):
    """
    Run evaluation on the pipeline.
    """
    with open(ground_truth_path, 'r') as f:
        ground_truth = json.load(f)
    
    evaluator = Evaluator()
    predictions = []
    references = []
    
    for item in ground_truth:
        response = pipeline.run(item['question'])
        predictions.append(response)
        references.append(item['answer'])
        
    metrics = evaluator.compute_metrics(predictions, references)
    print(f"Evaluation Results: {metrics}")
