from torch.optim import AdamW

def get_optimizer(model, learning_rate):
    """
    Get optimizer.
    """
    return AdamW(model.parameters(), lr=learning_rate)
