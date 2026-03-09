"""
FastAPI server for Mediguide AI chatbot
"""
from fastapi import FastAPI, HTTPException, Depends, Security
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import uvicorn

from config import API_KEY, API_HOST, API_PORT, SUPPORTED_LANGUAGES
from utils.language_detector import detect_language, is_supported_language
from translation_service import translation_service
from llm_service import llm_service

# Initialize FastAPI app
app = FastAPI(
    title="Mediguide AI API",
    description="Multilingual Medical AI Chatbot API",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Security
security = HTTPBearer()

# Request/Response models
class ChatRequest(BaseModel):
    message: str
    language: str = "auto"

class ChatResponse(BaseModel):
    answer: str
    language: str
    detected_language: Optional[str] = None

# API Key validation
def verify_api_key(credentials: HTTPAuthorizationCredentials = Security(security)):
    """Verify API key from Authorization header"""
    if credentials.credentials != API_KEY:
        raise HTTPException(
            status_code=401,
            detail="Invalid API key"
        )
    return credentials.credentials

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "service": "Mediguide AI",
        "version": "1.0.0",
        "status": "running",
        "supported_languages": list(SUPPORTED_LANGUAGES.keys())
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}

@app.post("/chat", response_model=ChatResponse)
async def chat(
    request: ChatRequest,
    api_key: str = Depends(verify_api_key)
):
    """
    Main chat endpoint for medical questions
    
    Pipeline:
    1. Detect language (if auto)
    2. Translate to English
    3. Generate medical response
    4. Translate back to original language
    5. Return response
    """
    try:
        message = request.message.strip()
        
        if not message:
            raise HTTPException(status_code=400, detail="Message cannot be empty")
        
        # Step 1: Detect language
        if request.language == "auto":
            detected_lang = detect_language(message)
        else:
            detected_lang = request.language
        
        if not is_supported_language(detected_lang):
            raise HTTPException(
                status_code=400,
                detail=f"Language '{detected_lang}' is not supported"
            )
        
        print(f"Processing message in language: {detected_lang}")
        
        # Step 2: Translate to English (if needed)
        if detected_lang != "en":
            english_message = translation_service.translate_to_english(
                message,
                detected_lang
            )
            print(f"Translated to English: {english_message}")
        else:
            english_message = message
        
        # Step 3: Generate medical response
        english_response = llm_service.generate_response(english_message)
        print(f"Generated response: {english_response}")
        
        # Step 4: Translate back to original language (if needed)
        if detected_lang != "en":
            final_response = translation_service.translate_from_english(
                english_response,
                detected_lang
            )
        else:
            final_response = english_response
        
        # Step 5: Return response
        return ChatResponse(
            answer=final_response,
            language=detected_lang,
            detected_language=detected_lang if request.language == "auto" else None
        )
        
    except HTTPException:
        raise
    except Exception as e:
        print(f"Error processing request: {e}")
        raise HTTPException(
            status_code=500,
            detail=f"Internal server error: {str(e)}"
        )

@app.get("/languages")
async def get_supported_languages():
    """Get list of supported languages"""
    return {
        "supported_languages": SUPPORTED_LANGUAGES
    }

if __name__ == "__main__":
    print("=" * 60)
    print("Starting Mediguide AI API Server")
    print("=" * 60)
    print(f"Host: {API_HOST}")
    print(f"Port: {API_PORT}")
    print(f"API Key: {API_KEY[:10]}...")
    print("=" * 60)
    
    uvicorn.run(
        app,
        host=API_HOST,
        port=API_PORT,
        log_level="info"
    )
