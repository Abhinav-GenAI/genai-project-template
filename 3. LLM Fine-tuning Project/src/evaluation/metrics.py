import evaluate

def compute_metrics(eval_preds):
    """
    Compute metrics for evaluation.
    """
    metric = evaluate.load("accuracy")
    logits, labels = eval_preds
    predictions = logits.argmax(axis=-1)
    return metric.compute(predictions=predictions, references=labels)
