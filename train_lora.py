"""
LoRA fine-tuning script for Llama-3.2-3B
"""
import torch
from transformers import (
    AutoTokenizer,
    AutoModelForCausalLM,
    TrainingArguments,
    Trainer,
    DataCollatorForLanguageModeling
)
from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training
from dataset_loader import prepare_training_data
from config import (
    MODELS_DIR,
    FINETUNED_MODEL_PATH,
    LORA_CONFIG,
    TRAINING_ARGS
)

def tokenize_function(examples, tokenizer, max_length=512):
    """Tokenize the training examples"""
    return tokenizer(
        examples["text"],
        truncation=True,
        max_length=max_length,
        padding="max_length"
    )

def train_lora_model():
    """Train Llama model with LoRA"""
    print("=" * 60)
    print("Starting LoRA Fine-tuning")
    print("=" * 60)
    
    # Load base model and tokenizer
    print("\n1. Loading base model...")
    model_path = MODELS_DIR / "llama-3.2-3b"
    
    tokenizer = AutoTokenizer.from_pretrained(str(model_path))
    tokenizer.pad_token = tokenizer.eos_token
    
    model = AutoModelForCausalLM.from_pretrained(
        str(model_path),
        load_in_8bit=True,
        device_map="auto",
        torch_dtype=torch.float16
    )
    
    # Prepare model for training
    print("2. Preparing model for k-bit training...")
    model = prepare_model_for_kbit_training(model)
    
    # Configure LoRA
    print("3. Configuring LoRA...")
    lora_config = LoraConfig(**LORA_CONFIG)
    model = get_peft_model(model, lora_config)
    
    print(f"Trainable parameters: {model.print_trainable_parameters()}")
    
    # Load and tokenize dataset
    print("\n4. Loading and tokenizing dataset...")
    dataset = prepare_training_data()
    tokenized_dataset = dataset.map(
        lambda x: tokenize_function(x, tokenizer),
        batched=True,
        remove_columns=dataset.column_names
    )
    
    # Setup training
    print("5. Setting up training...")
    training_args = TrainingArguments(**TRAINING_ARGS)
    
    data_collator = DataCollatorForLanguageModeling(
        tokenizer=tokenizer,
        mlm=False
    )
    
    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=tokenized_dataset,
        data_collator=data_collator
    )
    
    # Train
    print("\n6. Starting training...")
    trainer.train()
    
    # Save fine-tuned model
    print(f"\n7. Saving fine-tuned model to {FINETUNED_MODEL_PATH}...")
    FINETUNED_MODEL_PATH.mkdir(exist_ok=True)
    
    model.save_pretrained(str(FINETUNED_MODEL_PATH))
    tokenizer.save_pretrained(str(FINETUNED_MODEL_PATH))
    
    print("\n" + "=" * 60)
    print("✓ Fine-tuning complete!")
    print(f"Model saved to: {FINETUNED_MODEL_PATH}")
    print("=" * 60)

if __name__ == "__main__":
    train_lora_model()
