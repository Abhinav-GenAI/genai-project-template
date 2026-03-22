from transformers import AutoTokenizer

def load_tokenizer(model_name: str):
    """
    Load tokenizer from HuggingFace Hub.
    """
    tokenizer = AutoTokenizer.from_pretrained(model_name, trust_remote_code=True)
    tokenizer.pad_token = tokenizer.eos_token
    return tokenizer
