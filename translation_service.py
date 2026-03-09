"""
Simplified translation service using deep-translator
Works with Python 3.13 and doesn't require authentication
"""
from deep_translator import GoogleTranslator
from config import SUPPORTED_LANGUAGES
from utils.language_detector import detect_language

class TranslationService:
    """Handle translation between English and Indian languages using Google Translate"""
    
    def __init__(self):
        print("Initializing translation service with Google Translate...")
        print("✓ Translation service ready")
    
    def translate_to_english(self, text: str, source_lang: str) -> str:
        """
        Translate from Indian language to English
        
        Args:
            text: Input text in Indian language
            source_lang: Source language code (e.g., 'hi', 'ta')
            
        Returns:
            Translated English text
        """
        if source_lang == "en":
            return text
        
        try:
            translator = GoogleTranslator(source=source_lang, target='en')
            result = translator.translate(text)
            return result
        except Exception as e:
            print(f"Translation error: {e}")
            return text
    
    def translate_from_english(self, text: str, target_lang: str) -> str:
        """
        Translate from English to Indian language
        
        Args:
            text: Input text in English
            target_lang: Target language code (e.g., 'hi', 'ta')
            
        Returns:
            Translated text in target language
        """
        if target_lang == "en":
            return text
        
        try:
            translator = GoogleTranslator(source='en', target=target_lang)
            result = translator.translate(text)
            return result
        except Exception as e:
            print(f"Translation error: {e}")
            return text

# Global translation service instance
translation_service = TranslationService()
