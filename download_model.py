"""
Script to download required models
"""
from transformers import AutoTokenizer, AutoModelForCausalLM
from config import BASE_MODEL_NAME, MODELS_DIR
import torch

def download_llama_model():
    """Download Llama-3.2-3B model and tokenizer"""
    print(f"Downloading {BASE_MODEL_NAME}...")
    
    try:
        # Download tokenizer
        print("Downloading tokenizer...")
        tokenizer = AutoTokenizer.from_pretrained(BASE_MODEL_NAME)
        tokenizer.save_pretrained(MODELS_DIR / "llama-3.2-3b")
        
        # Download model with 8-bit quantization
        print("Downloading model (this may take a while)...")
        model = AutoModelForCausalLM.from_pretrained(
            BASE_MODEL_NAME,
            load_in_8bit=True,
            device_map="auto",
            torch_dtype=torch.float16
        )
        model.save_pretrained(MODELS_DIR / "llama-3.2-3b")
        
        print(f"✓ Model downloaded successfully to {MODELS_DIR / 'llama-3.2-3b'}")
        
    except Exception as e:
        print(f"✗ Error downloading model: {e}")
        print("\nNote: You may need to:")
        print("1. Accept the Llama license on HuggingFace")
        print("2. Login with: huggingface-cli login")
        raise

def download_translation_models():
    """Download IndicTrans2 translation models"""
    print("\nDownloading translation models...")
    
    try:
        from transformers import AutoModelForSeq2SeqLM
        
        # Download Indic to English model
        print("Downloading Indic->English translation model...")
        model_indic_en = AutoModelForSeq2SeqLM.from_pretrained(
            "ai4bharat/indictrans2-indic-en-1B"
        )
        tokenizer_indic_en = AutoTokenizer.from_pretrained(
            "ai4bharat/indictrans2-indic-en-1B"
        )
        
        model_indic_en.save_pretrained(MODELS_DIR / "indictrans2-indic-en")
        tokenizer_indic_en.save_pretrained(MODELS_DIR / "indictrans2-indic-en")
        
        # Download English to Indic model
        print("Downloading English->Indic translation model...")
        model_en_indic = AutoModelForSeq2SeqLM.from_pretrained(
            "ai4bharat/indictrans2-en-indic-1B"
        )
        tokenizer_en_indic = AutoTokenizer.from_pretrained(
            "ai4bharat/indictrans2-en-indic-1B"
        )
        
        model_en_indic.save_pretrained(MODELS_DIR / "indictrans2-en-indic")
        tokenizer_en_indic.save_pretrained(MODELS_DIR / "indictrans2-en-indic")
        
        print("✓ Translation models downloaded successfully")
        
    except Exception as e:
        print(f"✗ Error downloading translation models: {e}")
        raise

if __name__ == "__main__":
    print("=" * 60)
    print("Mediguide AI - Model Download Script")
    print("=" * 60)
    
    download_llama_model()
    download_translation_models()
    
    print("\n" + "=" * 60)
    print("All models downloaded successfully!")
    print("=" * 60)
