# 🏥 Mediguide AI - Multilingual Medical Chatbot Backend

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.109+-green.svg)](https://fastapi.tiangolo.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Production%20Ready-brightgreen.svg)]()

A complete, production-ready backend system for a multilingual medical AI chatbot that supports **13 Indian languages + English**. Built with FastAPI, FLAN-T5-Large, and Google Translate.

## 🌟 Features

- **🌍 Multilingual Support**: 13 Indian languages + English
- **🤖 AI-Powered**: FLAN-T5-Large model for medical Q&A
- **🔄 Auto Translation**: Automatic language detection and translation
- **🔐 Secure API**: Bearer token authentication
- **📊 Production Ready**: Complete deployment guides included
- **🐳 Docker Support**: Containerization ready
- **📈 Monitoring**: Built-in performance monitoring tools
- **📚 Comprehensive Docs**: 8+ detailed guides

## 🚀 Quick Start

### Prerequisites

- Python 3.10+
- 16GB+ RAM (recommended)
- 15GB+ disk space

### Installation

```bash
# Clone the repository
git clone https://github.com/M-Mahek-03/MediGuide-Lama.git
cd MediGuide-Lama/mediguide_ai

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env and set your API key

# Download models (takes 10-20 minutes)
python download_models_auto.py

# Start the server
./start_server.sh
```

The API will be available at `http://localhost:8000`

## 📖 Documentation

- **[Quick Start Guide](QUICKSTART.md)** - Get running in 5 minutes
- **[Complete Guide](COMPLETE_GUIDE.md)** - Everything you need to know
- **[Production Deployment](PRODUCTION_DEPLOYMENT.md)** - Deploy to production
- **[Setup Complete](SETUP_COMPLETE.md)** - Setup verification
- **[API Documentation](http://localhost:8000/docs)** - Interactive API docs (when server is running)

## 🌐 Supported Languages

| Language   | Code | Status |
|-----------|------|--------|
| English   | en   | ✅     |
| Hindi     | hi   | ✅     |
| Marathi   | mr   | ✅     |
| Gujarati  | gu   | ✅     |
| Tamil     | ta   | ✅     |
| Telugu    | te   | ✅     |
| Kannada   | kn   | ✅     |
| Malayalam | ml   | ✅     |
| Bengali   | bn   | ✅     |
| Punjabi   | pa   | ✅     |
| Urdu      | ur   | ✅     |
| Odia      | or   | ✅     |
| Assamese  | as   | ✅     |

## 🔌 API Usage

### Health Check

```bash
curl http://localhost:8000/health
```

### Chat Endpoint (English)

```bash
curl -X POST "http://localhost:8000/chat" \
  -H "Authorization: Bearer your_secure_api_key_here" \
  -H "Content-Type: application/json" \
  -d '{
    "message": "What are the symptoms of diabetes?",
    "language": "en"
  }'
```

### Chat Endpoint (Hindi - Auto-detect)

```bash
curl -X POST "http://localhost:8000/chat" \
  -H "Authorization: Bearer your_secure_api_key_here" \
  -H "Content-Type: application/json" \
  -d '{
    "message": "बुखार के लक्षण क्या हैं",
    "language": "auto"
  }'
```

## 💻 Integration Examples

### JavaScript (React)

```javascript
async function askMediguide(question, language = 'auto') {
  const response = await fetch('http://localhost:8000/chat', {
    method: 'POST',
    headers: {
      'Authorization': 'Bearer your_secure_api_key_here',
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({
      message: question,
      language: language
    })
  });
  
  const data = await response.json();
  return data.answer;
}
```

### Python

```python
import requests

def ask_mediguide(question, language='auto'):
    url = 'http://localhost:8000/chat'
    headers = {
        'Authorization': 'Bearer your_secure_api_key_here',
        'Content-Type': 'application/json'
    }
    data = {
        'message': question,
        'language': language
    }
    
    response = requests.post(url, json=data, headers=headers)
    return response.json()['answer']
```

## 🏗️ Architecture

```
User Question (Any Language)
    ↓
Language Detection (langdetect)
    ↓
Translation to English (Google Translate)
    ↓
AI Processing (FLAN-T5-Large)
    ↓
Translation to Original Language
    ↓
Response Returned via API
```

## 📁 Project Structure

```
mediguide_ai/
├── api_server.py              # FastAPI server
├── llm_service.py             # LLM inference
├── translation_service.py     # Translation pipeline
├── config.py                  # Configuration
├── dataset_loader.py          # Dataset management
├── train_lora.py              # Fine-tuning script
├── test_api.py                # Testing suite
├── monitor.py                 # Performance monitoring
├── Dockerfile                 # Docker configuration
├── docker-compose.yml         # Docker Compose
├── requirements.txt           # Dependencies
├── models/                    # AI models
├── datasets/                  # Training data
└── utils/                     # Utility functions
```

## 🐳 Docker Deployment

```bash
# Build and run with Docker Compose
docker-compose up -d

# Check status
docker-compose ps

# View logs
docker-compose logs -f
```

## 🧪 Testing

```bash
# Run test suite
python test_api.py

# Performance monitoring
python monitor.py

# Continuous monitoring
python monitor.py monitor
```

## 🔧 Configuration

Edit `.env` file:

```env
MEDIGUIDE_API_KEY=your_secure_api_key_here
API_HOST=0.0.0.0
API_PORT=8000
```

## 📊 Performance

- **Model Size**: 1.7GB (FLAN-T5-Large)
- **Memory Usage**: ~4-6GB RAM
- **Response Time**: 2-5 seconds per request
- **Concurrent Requests**: Supported
- **Device**: CPU (GPU optional)

## 🛠️ Development

### Fine-tuning the Model

```bash
# Add your medical Q&A data to datasets/medical_qa_extended.json
# Then run fine-tuning
python train_lora.py
```

### Adding More Languages

Edit `config.py` and add language codes to `SUPPORTED_LANGUAGES`.

## 🚀 Production Deployment

See [PRODUCTION_DEPLOYMENT.md](PRODUCTION_DEPLOYMENT.md) for complete production setup including:

- Server configuration
- Nginx reverse proxy
- SSL/HTTPS setup
- Systemd service
- Monitoring and logging
- Backup strategies
- Security hardening

## 📈 Monitoring

```bash
# Run performance test
python monitor.py

# Continuous health monitoring
python monitor.py monitor
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👥 Authors

- **Mahek Mukadam** - [@M-Mahek-03](https://github.com/M-Mahek-03)

## 🙏 Acknowledgments

- FLAN-T5 model by Google
- FastAPI framework
- HuggingFace Transformers
- Google Translate API

## 📞 Support

For issues or questions:
- Open an issue on GitHub
- Check the [documentation](COMPLETE_GUIDE.md)
- Review the [troubleshooting guide](COMPLETE_GUIDE.md#troubleshooting)

## 🔗 Links

- **Repository**: https://github.com/M-Mahek-03/MediGuide-Lama
- **Documentation**: [Complete Guide](COMPLETE_GUIDE.md)
- **API Docs**: http://localhost:8000/docs (when running)

## ⚠️ Disclaimer

This is a medical information chatbot for educational purposes. Always consult qualified healthcare professionals for medical advice.

---

**Built with ❤️ for better healthcare accessibility**
