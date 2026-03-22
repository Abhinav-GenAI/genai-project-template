from sacrebleu import sentence_bleu

def compute_bleu(prediction: str, reference: str) -> float:
    return sentence_bleu(prediction, [reference]).score / 100
