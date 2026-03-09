# Mediguide AI - Multilingual Medical Chatbot

A complete backend system for a multilingual medical AI chatbot that supports 13 Indian languages using Llama-3.2-3B and IndicTrans2.

## Features

- **13 Language Support**: English, Hindi, Marathi, Gujarati, Tamil, Telugu, Kannada, Malayalam, Bengali, Punjabi, Urdu, Odia, Assamese
- **Local Inference**: Runs completely on your PC
- **Translation Pipeline**: Automatic language detection and translation
- **LoRA Fine-tuning**: Efficient model customization
- **REST API**: FastAPI-based API with authentication
- **8-bit Quantization**: Optimized for CPU/low-memory systems

## Architecture

```
User Question (Any Language)
    ↓
Detect Language
    ↓
Translate to English (IndicTrans2)
    ↓
Generate Answer (Llama-3.2-3B)
    ↓
Translate to Original Language
    ↓
Return Response
```

## Installation

### Prerequisites

- Python 3.10+
- 16GB+ RAM recommended
- CUDA-capable GPU (optional, but recommended)

### Setup

1. Clone and navigate to the project:
```bash
cd mediguide_ai
```

2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure environment:
```bash
cp .env.example .env
# Edit .env and set your API key
```

5. Login to HuggingFace (required for Llama):
```bash
huggingface-cli login
```

## Usage

### Step 1: Download Models

```bash
python download_model.py
```

This downloads:
- Llama-3.2-3B model
- IndicTrans2 translation models

### Step 2: Prepare Dataset (Optional)

```bash
python dataset_loader.py
```

### Step 3: Fine-tune Model (Optional)

```bash
python train_lora.py
```

This trains the model on medical Q&A data using LoRA.

### Step 4: Start API Server

```bash
uvicorn api_server:app --reload
```

Or:

```bash
python api_server.py
```

The API will be available at `http://localhost:8000`

## API Usage

### Authentication

All requests require an API key in the Authorization header:

```
Authorization: Bearer your_api_key_here
```

### Endpoints

#### POST /chat

Send a medical question and get an answer.

**Request:**
```json
{
  "message": "मुझे बुखार और सिरदर्द है क्या करूं",
  "language": "auto"
}
```

**Response:**
```json
{
  "answer": "बुखार और सिरदर्द कई स्थितियों का संकेत हो सकते हैं...",
  "language": "hi",
  "detected_language": "hi"
}
```

#### GET /languages

Get list of supported languages.

#### GET /health

Health check endpoint.

### Example cURL Request

```bash
curl -X POST "http://localhost:8000/chat" \
  -H "Authorization: Bearer mediguide_default_key_change_in_production" \
  -H "Content-Type: application/json" \
  -d '{
    "message": "What are the symptoms of diabetes?",
    "language": "en"
  }'
```

### Example Python Client

```python
import requests

url = "http://localhost:8000/chat"
headers = {
    "Authorization": "Bearer your_api_key_here",
    "Content-Type": "application/json"
}
data = {
    "message": "मुझे बुखार है",
    "language": "auto"
}

response = requests.post(url, json=data, headers=headers)
print(response.json())
```

## Project Structure

```
mediguide_ai/
├── api_server.py           # FastAPI server
├── config.py               # Configuration
├── dataset_loader.py       # Dataset preparation
├── download_model.py       # Model download script
├── llm_service.py          # LLM inference service
├── train_lora.py           # LoRA fine-tuning
├── translation_service.py  # Translation pipeline
├── requirements.txt        # Dependencies
├── .env.example           # Environment template
├── utils/
│   └── language_detector.py  # Language detection
├── models/                 # Downloaded models
├── datasets/              # Training datasets
└── training/              # Training checkpoints
```

## Configuration

Edit `config.py` or `.env` to customize:

- API key and port
- Model paths
- LoRA parameters
- Training arguments
- Supported languages

## Supported Languages

| Code | Language   |
|------|-----------|
| en   | English   |
| hi   | Hindi     |
| mr   | Marathi   |
| gu   | Gujarati  |
| ta   | Tamil     |
| te   | Telugu    |
| kn   | Kannada   |
| ml   | Malayalam |
| bn   | Bengali   |
| pa   | Punjabi   |
| ur   | Urdu      |
| or   | Odia      |
| as   | Assamese  |

## Performance Tips

1. **GPU Acceleration**: Use CUDA-enabled GPU for faster inference
2. **Quantization**: 8-bit quantization is enabled by default
3. **Batch Processing**: Process multiple requests in batches
4. **Model Caching**: Models are loaded once and cached in memory

## Troubleshooting

### Out of Memory

- Reduce batch size in training config
- Use CPU-only mode
- Close other applications

### Model Download Issues

- Ensure you've accepted Llama license on HuggingFace
- Login with: `huggingface-cli login`
- Check internet connection

### Translation Errors

- Verify IndicTrans2 models are downloaded
- Check language code is supported
- Ensure input text is not empty

## Security

- Change default API key in production
- Use HTTPS in production
- Implement rate limiting
- Add request validation
- Monitor API usage

## License

This project uses:
- Llama-3.2-3B (Meta license)
- IndicTrans2 (MIT license)

## Disclaimer

This is a medical information chatbot for educational purposes. Always consult qualified healthcare professionals for medical advice.
