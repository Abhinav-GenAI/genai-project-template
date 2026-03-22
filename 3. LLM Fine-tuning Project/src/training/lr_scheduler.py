from transformers import get_scheduler

def get_lr_scheduler(optimizer, num_training_steps, warmup_steps):
    """
    Get learning rate scheduler.
    """
    return get_scheduler(
        "linear",
        optimizer=optimizer,
        num_warmup_steps=warmup_steps,
        num_training_steps=num_training_steps
    )
