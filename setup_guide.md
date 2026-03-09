# Mediguide AI - Setup Guide

## Current Status: ✅ Dependencies Installed

All Python packages are successfully installed in the virtual environment.

## Next Steps

### Step 1: HuggingFace Login (Required)

You need to login to HuggingFace to download the Llama-3.2-3B model.

**Option A: Using Token (Recommended)**

1. Go to https://huggingface.co/settings/tokens
2. Create a new token (or use existing one)
3. Copy the token
4. Run this command:

```bash
cd mediguide_ai
source venv/bin/activate
huggingface-cli login
# Paste your token when prompted
```

**Option B: Skip Llama and Use Alternative**

If you don't have access to Llama, you can modify the code to use an open model like:
- `google/flan-t5-large`
- `microsoft/phi-2`
- `mistralai/Mistral-7B-v0.1`

### Step 2: Download Models

After logging in, run:

```bash
cd mediguide_ai
source venv/bin/activate
python download_model.py
```

**Expected Download Sizes:**
- Llama-3.2-3B: ~6GB
- IndicTrans2 (Indic→English): ~2GB
- IndicTrans2 (English→Indic): ~2GB
- **Total: ~10GB**

**Time Estimate:** 15-30 minutes depending on internet speed

### Step 3: (Optional) Fine-tune Model

```bash
python train_lora.py
```

This step is optional. You can skip it and use the base model.

### Step 4: Start the Server

```bash
./start_server.sh
```

Or manually:

```bash
source venv/bin/activate
python api_server.py
```

### Step 5: Test the API

```bash
python test_api.py
```

Or use cURL:

```bash
curl -X POST "http://localhost:8000/chat" \
  -H "Authorization: Bearer mediguide_default_key_change_in_production" \
  -H "Content-Type: application/json" \
  -d '{"message": "What are symptoms of fever?", "language": "en"}'
```

## Troubleshooting

### "Access denied" for Llama model

1. Go to https://huggingface.co/meta-llama/Llama-3.2-3B
2. Click "Agree and access repository"
3. Wait for approval (usually instant)
4. Try downloading again

### Out of disk space

The models require ~10GB of free space. Free up space and try again.

### Out of memory during inference

The system uses 8-bit quantization to reduce memory usage. If you still face issues:
- Close other applications
- Reduce batch size in config.py
- Use a smaller model

## What's Already Done ✅

- ✅ Virtual environment created
- ✅ All dependencies installed (FastAPI, PyTorch, Transformers, etc.)
- ✅ Project structure created
- ✅ Configuration files set up
- ✅ API server code ready
- ✅ Translation pipeline implemented
- ✅ Training scripts prepared

## What You Need to Do

1. Login to HuggingFace (interactive, requires your token)
2. Download models (automated, but takes time)
3. Start the server (automated)

## Need Help?

Check the README.md for detailed documentation or QUICKSTART.md for quick commands.
