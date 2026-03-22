import torch

def compute_perplexity(logits, labels):
    loss = torch.nn.functional.cross_entropy(logits, labels)
    return torch.exp(loss).item()
