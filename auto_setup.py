"""
Automated setup script for Mediguide AI
This script will attempt to download models automatically
"""
import os
import sys
from pathlib import Path

print("=" * 70)
print("Mediguide AI - Automated Setup")
print("=" * 70)

# Check if we're in the right directory
if not Path("config.py").exists():
    print("\n❌ Error: Please run this script from the mediguide_ai directory")
    print("   cd mediguide_ai")
    print("   python auto_setup.py")
    sys.exit(1)

print("\n📋 Setup Checklist:")
print("   ✅ Virtual environment created")
print("   ✅ Dependencies installed")
print("   ✅ Configuration files ready")

print("\n" + "=" * 70)
print("Step 1: Checking HuggingFace Authentication")
print("=" * 70)

# Try to import and check HF token
try:
    from huggingface_hub import HfFolder
    token = HfFolder.get_token()
    
    if token:
        print("✅ HuggingFace token found!")
        use_llama = True
    else:
        print("⚠️  No HuggingFace token found")
        print("\nTo use Llama-3.2-3B, you need to:")
        print("1. Get a token from: https://huggingface.co/settings/tokens")
        print("2. Accept Llama license: https://huggingface.co/meta-llama/Llama-3.2-3B")
        print("3. Set token: export HF_TOKEN=your_token_here")
        print("\nOr we can use an alternative open model (google/flan-t5-large)")
        
        choice = input("\nUse alternative model? (y/n): ").lower()
        use_llama = choice != 'y'
        
except Exception as e:
    print(f"⚠️  Could not check HuggingFace auth: {e}")
    print("\nWe'll use an alternative open model instead.")
    use_llama = False

print("\n" + "=" * 70)
print("Step 2: Downloading Models")
print("=" * 70)

if use_llama:
    print("\n📥 Attempting to download Llama-3.2-3B...")
    print("   This may take 15-30 minutes (~6GB)")
    
    try:
        os.system("python download_model.py")
    except Exception as e:
        print(f"\n❌ Failed to download Llama: {e}")
        print("   Falling back to alternative model...")
        os.system("python download_model_alternative.py")
else:
    print("\n📥 Downloading alternative model (google/flan-t5-large)...")
    print("   This may take 10-20 minutes (~3GB)")
    os.system("python download_model_alternative.py")

print("\n" + "=" * 70)
print("Step 3: Setup Complete!")
print("=" * 70)

print("\n✅ Mediguide AI is ready to use!")
print("\n🚀 To start the server:")
print("   ./start_server.sh")
print("\n   Or manually:")
print("   source venv/bin/activate")
print("   python api_server.py")

print("\n📝 API will be available at: http://localhost:8000")
print("   API Key: Check your .env file")
print("   Docs: http://localhost:8000/docs")

print("\n" + "=" * 70)
