from .base_model import BaseModel
from .qlora_config import get_bnb_config

def load_model(config):
    """
    Load model based on configuration.
    """
    bnb_config = None
    if config['quantization']['load_in_4bit']:
        bnb_config = get_bnb_config()
        
    base_model = BaseModel(config['model']['name'], quantization_config=bnb_config)
    return base_model.load()
