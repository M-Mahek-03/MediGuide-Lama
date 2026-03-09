# Mediguide AI - Quick Start Guide

## Setup (One-time)

### 1. Install Dependencies
```bash
# Already done! ✓
# Dependencies are installed in mediguide_ai/venv/
```

### 2. Configure API Key
```bash
# Edit the .env file and set your API key
nano .env
# Change: MEDIGUIDE_API_KEY=your_secure_api_key_here
```

### 3. Login to HuggingFace
```bash
# Required to download Llama model
pip install huggingface-cli
huggingface-cli login
# Enter your HuggingFace token
```

### 4. Download Models
```bash
source venv/bin/activate
python download_model.py
```

This will download:
- Llama-3.2-3B (~6GB)
- IndicTrans2 translation models (~2GB each)

**Note:** This may take 15-30 minutes depending on your internet speed.

### 5. (Optional) Fine-tune the Model
```bash
python train_lora.py
```

This trains the model on medical Q&A data. Skip this step to use the base model.

## Running the Server

### Start the API Server
```bash
# Option 1: Using the startup script
chmod +x start_server.sh
./start_server.sh

# Option 2: Manual start
source venv/bin/activate
python api_server.py
```

The server will start on `http://localhost:8000`

## Testing the API

### Test with cURL
```bash
curl -X POST "http://localhost:8000/chat" \
  -H "Authorization: Bearer mediguide_default_key_change_in_production" \
  -H "Content-Type: application/json" \
  -d '{
    "message": "What are the symptoms of diabetes?",
    "language": "en"
  }'
```

### Test with Python
```bash
python test_api.py
```

### Test in Browser
Open: http://localhost:8000/docs

This opens the interactive API documentation (Swagger UI).

## API Endpoints

### POST /chat
Send a medical question and get an answer.

**Request:**
```json
{
  "message": "मुझे बुखार है",
  "language": "auto"
}
```

**Response:**
```json
{
  "answer": "बुखार के लिए आराम करें...",
  "language": "hi",
  "detected_language": "hi"
}
```

### GET /languages
Get list of supported languages.

### GET /health
Health check endpoint.

## Supported Languages

- English (en)
- Hindi (hi)
- Marathi (mr)
- Gujarati (gu)
- Tamil (ta)
- Telugu (te)
- Kannada (kn)
- Malayalam (ml)
- Bengali (bn)
- Punjabi (pa)
- Urdu (ur)
- Odia (or)
- Assamese (as)

## Troubleshooting

### "Models not found" error
Run: `python download_model.py`

### Out of memory
- Close other applications
- Reduce batch size in config.py
- Use CPU-only mode (automatic if no GPU)

### Translation not working
- Verify IndicTrans2 models are downloaded
- Check language code is supported

### API key error
- Check .env file has correct API key
- Ensure Authorization header is set correctly

## Next Steps

1. Integrate with your Mediguide website
2. Add more medical Q&A data for fine-tuning
3. Implement rate limiting for production
4. Set up HTTPS for secure communication
5. Add logging and monitoring

## Support

For issues or questions, check the README.md file for detailed documentation.
