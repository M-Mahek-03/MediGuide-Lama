#!/bin/bash

# Mediguide AI - Server Startup Script

echo "=========================================="
echo "Mediguide AI - Starting Server"
echo "=========================================="

# Activate virtual environment
source venv/bin/activate

# Check if models are downloaded
if [ ! -d "models/llama-3.2-3b" ]; then
    echo "⚠️  Models not found. Please run: python download_model.py"
    exit 1
fi

# Start the API server
echo "Starting API server on http://localhost:8000"
echo "API Key: Check your .env file"
echo "=========================================="

python api_server.py
