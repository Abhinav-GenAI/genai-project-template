from transformers import BitsAndBytesConfig
import torch

def get_bnb_config():
    """
    Get BitsAndBytes configuration for QLoRA.
    """
    return BitsAndBytesConfig(
        load_in_4bit=True,
        bnb_4bit_quant_type="nf4",
        bnb_4bit_compute_dtype=torch.float16,
        bnb_4bit_use_double_quant=False,
    )
