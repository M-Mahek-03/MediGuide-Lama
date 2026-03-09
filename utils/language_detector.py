"""
Language detection utility
"""
from langdetect import detect, LangDetectException
from config import SUPPORTED_LANGUAGES

def detect_language(text: str) -> str:
    """
    Detect the language of input text
    
    Args:
        text: Input text string
        
    Returns:
        Language code (e.g., 'en', 'hi', 'ta')
    """
    try:
        detected = detect(text)
        
        # Map langdetect codes to our supported languages
        lang_map = {
            "en": "en",
            "hi": "hi",
            "mr": "mr",
            "gu": "gu",
            "ta": "ta",
            "te": "te",
            "kn": "kn",
            "ml": "ml",
            "bn": "bn",
            "pa": "pa",
            "ur": "ur",
            "or": "or",
            "as": "as"
        }
        
        return lang_map.get(detected, "en")
    except LangDetectException:
        # Default to English if detection fails
        return "en"

def is_supported_language(lang_code: str) -> bool:
    """
    Check if language is supported
    
    Args:
        lang_code: Language code
        
    Returns:
        True if supported, False otherwise
    """
    return lang_code in SUPPORTED_LANGUAGES
