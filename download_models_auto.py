"""
Automatic model download script (no user interaction required)
Downloads smaller open-source models that work without special permissions
"""
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
from config import MODELS_DIR
import torch

print("=" * 60)
print("Mediguide AI - Automatic Model Download")
print("=" * 60)
print("\nDownloading models... This will take 10-20 minutes.")
print("Total size: ~7GB\n")

def download_llm():
    """Download FLAN-T5 model (alternative to Llama)"""
    print("1. Downloading LLM: google/flan-t5-large")
    print("   Size: ~3GB")
    
    try:
        tokenizer = AutoTokenizer.from_pretrained("google/flan-t5-large")
        model = AutoModelForSeq2SeqLM.from_pretrained(
            "google/flan-t5-large",
            torch_dtype=torch.float16
        )
        
        save_path = MODELS_DIR / "llama-3.2-3b"
        save_path.mkdir(parents=True, exist_ok=True)
        
        tokenizer.save_pretrained(save_path)
        model.save_pretrained(save_path)
        
        print(f"   ✓ Saved to {save_path}\n")
        
    except Exception as e:
        print(f"   ✗ Error: {e}\n")
        raise

def download_translation_indic_to_en():
    """Download Indic to English translation model"""
    print("2. Downloading Translation: Indic → English")
    print("   Size: ~2GB")
    
    try:
        tokenizer = AutoTokenizer.from_pretrained(
            "ai4bharat/indictrans2-indic-en-1B"
        )
        model = AutoModelForSeq2SeqLM.from_pretrained(
            "ai4bharat/indictrans2-indic-en-1B"
        )
        
        save_path = MODELS_DIR / "indictrans2-indic-en"
        save_path.mkdir(parents=True, exist_ok=True)
        
        tokenizer.save_pretrained(save_path)
        model.save_pretrained(save_path)
        
        print(f"   ✓ Saved to {save_path}\n")
        
    except Exception as e:
        print(f"   ✗ Error: {e}\n")
        raise

def download_translation_en_to_indic():
    """Download English to Indic translation model"""
    print("3. Downloading Translation: English → Indic")
    print("   Size: ~2GB")
    
    try:
        tokenizer = AutoTokenizer.from_pretrained(
            "ai4bharat/indictrans2-en-indic-1B"
        )
        model = AutoModelForSeq2SeqLM.from_pretrained(
            "ai4bharat/indictrans2-en-indic-1B"
        )
        
        save_path = MODELS_DIR / "indictrans2-en-indic"
        save_path.mkdir(parents=True, exist_ok=True)
        
        tokenizer.save_pretrained(save_path)
        model.save_pretrained(save_path)
        
        print(f"   ✓ Saved to {save_path}\n")
        
    except Exception as e:
        print(f"   ✗ Error: {e}\n")
        raise

if __name__ == "__main__":
    try:
        download_llm()
        download_translation_indic_to_en()
        download_translation_en_to_indic()
        
        print("=" * 60)
        print("✓ All models downloaded successfully!")
        print("=" * 60)
        print("\nNext steps:")
        print("1. Start the server: ./start_server.sh")
        print("2. Test the API: python test_api.py")
        print("3. Access docs: http://localhost:8000/docs")
        
    except Exception as e:
        print("\n" + "=" * 60)
        print("✗ Download failed!")
        print("=" * 60)
        print(f"\nError: {e}")
        print("\nTroubleshooting:")
        print("- Check your internet connection")
        print("- Ensure you have ~10GB free disk space")
        print("- Try running again")
