from peft import get_peft_model, prepare_model_for_kbit_training

def prepare_model_for_fine_tuning(model, lora_config):
    """
    Prepare model for fine-tuning (LoRA/QLoRA).
    """
    model.gradient_checkpointing_enable()
    model = prepare_model_for_kbit_training(model)
    model = get_peft_model(model, lora_config)
    return model
