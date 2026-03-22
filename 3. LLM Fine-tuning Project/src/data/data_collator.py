from transformers import DataCollatorForLanguageModeling

def get_data_collator(tokenizer):
    """
    Get data collator for language modeling.
    """
    return DataCollatorForLanguageModeling(tokenizer=tokenizer, mlm=False)
