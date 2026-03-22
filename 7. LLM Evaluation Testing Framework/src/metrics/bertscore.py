from bert_score import score

def compute_bertscore(predictions, references):
    P, R, F1 = score(predictions, references, lang="en")
    return {"precision": P.mean().item(), "recall": R.mean().item(), "f1": F1.mean().item()}
