from rouge_score import rouge_scorer

def compute_rouge(prediction: str, reference: str):
    scorer = rouge_scorer.RougeScorer(['rouge1', 'rouge2', 'rougeL'])
    return scorer.score(reference, prediction)
