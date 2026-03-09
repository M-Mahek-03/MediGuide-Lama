"""
Configuration file for Mediguide AI system
"""
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

# Base paths
BASE_DIR = Path(__file__).parent
MODELS_DIR = BASE_DIR / "models"
DATASETS_DIR = BASE_DIR / "datasets"
TRAINING_DIR = BASE_DIR / "training"

# Create directories
MODELS_DIR.mkdir(exist_ok=True)
DATASETS_DIR.mkdir(exist_ok=True)
TRAINING_DIR.mkdir(exist_ok=True)

# Model configuration
BASE_MODEL_NAME = "meta-llama/Llama-3.2-3B"
FINETUNED_MODEL_PATH = MODELS_DIR / "mediguide-llm"
TRANSLATION_MODEL = "ai4bharat/indictrans2-en-indic-1B"
TRANSLATION_MODEL_INDIC_EN = "ai4bharat/indictrans2-indic-en-1B"

# API configuration
API_KEY = os.getenv("MEDIGUIDE_API_KEY", "mediguide_default_key_change_in_production")
API_HOST = os.getenv("API_HOST", "0.0.0.0")
API_PORT = int(os.getenv("API_PORT", "8000"))

# Supported languages
SUPPORTED_LANGUAGES = {
    "en": "English",
    "hi": "Hindi",
    "mr": "Marathi",
    "gu": "Gujarati",
    "ta": "Tamil",
    "te": "Telugu",
    "kn": "Kannada",
    "ml": "Malayalam",
    "bn": "Bengali",
    "pa": "Punjabi",
    "ur": "Urdu",
    "or": "Odia",
    "as": "Assamese"
}

# Language code mapping for IndicTrans2
INDIC_TRANS_LANG_MAP = {
    "hi": "hin_Deva",
    "mr": "mar_Deva",
    "gu": "guj_Gujr",
    "ta": "tam_Taml",
    "te": "tel_Telu",
    "kn": "kan_Knda",
    "ml": "mal_Mlym",
    "bn": "ben_Beng",
    "pa": "pan_Guru",
    "ur": "urd_Arab",
    "or": "ory_Orya",
    "as": "asm_Beng"
}

# Training configuration
LORA_CONFIG = {
    "r": 16,
    "lora_alpha": 32,
    "target_modules": ["q_proj", "v_proj"],
    "lora_dropout": 0.05,
    "bias": "none",
    "task_type": "CAUSAL_LM"
}

TRAINING_ARGS = {
    "output_dir": str(TRAINING_DIR / "checkpoints"),
    "num_train_epochs": 3,
    "per_device_train_batch_size": 2,
    "gradient_accumulation_steps": 4,
    "learning_rate": 2e-4,
    "fp16": False,
    "logging_steps": 10,
    "save_steps": 100,
    "max_steps": 500
}

# Model loading configuration
MODEL_KWARGS = {
    "load_in_8bit": True,
    "device_map": "auto",
    "torch_dtype": "auto"
}
