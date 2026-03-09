"""
Alternative model download script using smaller/open models
Use this if you don't have access to Llama-3.2-3B
"""
from transformers import AutoTokenizer, AutoModelForCausalLM, AutoModelForSeq2SeqLM
from config import MODELS_DIR
import torch

print("=" * 60)
print("Mediguide AI - Alternative Model Download")
print("=" * 60)
print("\nThis script downloads alternative models that don't require")
print("special access permissions.\n")

def download_alternative_llm():
    """Download an alternative open-source LLM"""
    print("Downloading alternative LLM: google/flan-t5-large")
    print("This is a smaller model (~3GB) that works well for Q&A")
    
    try:
        # Download tokenizer
        print("\n1. Downloading tokenizer...")
        tokenizer = AutoTokenizer.from_pretrained("google/flan-t5-large")
        tokenizer.save_pretrained(MODELS_DIR / "llama-3.2-3b")
        
        # Download model
        print("2. Downloading model...")
        model = AutoModelForSeq2SeqLM.from_pretrained(
            "google/flan-t5-large",
            torch_dtype=torch.float16
        )
        model.save_pretrained(MODELS_DIR / "llama-3.2-3b")
        
        print(f"✓ Model downloaded to {MODELS_DIR / 'llama-3.2-3b'}")
        
    except Exception as e:
        print(f"✗ Error: {e}")
        raise

def download_translation_models():
    """Download IndicTrans2 translation models"""
    print("\n" + "=" * 60)
    print("Downloading translation models...")
    print("=" * 60)
    
    try:
        # Download Indic to English model
        print("\n1. Downloading Indic->English translation model...")
        model_indic_en = AutoModelForSeq2SeqLM.from_pretrained(
            "ai4bharat/indictrans2-indic-en-1B"
        )
        tokenizer_indic_en = AutoTokenizer.from_pretrained(
            "ai4bharat/indictrans2-indic-en-1B"
        )
        
        model_indic_en.save_pretrained(MODELS_DIR / "indictrans2-indic-en")
        tokenizer_indic_en.save_pretrained(MODELS_DIR / "indictrans2-indic-en")
        print("✓ Indic->English model downloaded")
        
        # Download English to Indic model
        print("\n2. Downloading English->Indic translation model...")
        model_en_indic = AutoModelForSeq2SeqLM.from_pretrained(
            "ai4bharat/indictrans2-en-indic-1B"
        )
        tokenizer_en_indic = AutoTokenizer.from_pretrained(
            "ai4bharat/indictrans2-en-indic-1B"
        )
        
        model_en_indic.save_pretrained(MODELS_DIR / "indictrans2-en-indic")
        tokenizer_en_indic.save_pretrained(MODELS_DIR / "indictrans2-en-indic")
        print("✓ English->Indic model downloaded")
        
    except Exception as e:
        print(f"✗ Error: {e}")
        raise

if __name__ == "__main__":
    print("\nStarting download process...")
    print("This will download approximately 7GB of models.\n")
    
    input("Press Enter to continue or Ctrl+C to cancel...")
    
    download_alternative_llm()
    download_translation_models()
    
    print("\n" + "=" * 60)
    print("✓ All models downloaded successfully!")
    print("=" * 60)
    print("\nYou can now start the server with:")
    print("  ./start_server.sh")
    print("\nOr:")
    print("  python api_server.py")
