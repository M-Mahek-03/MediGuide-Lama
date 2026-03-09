"""
LLM service for medical question answering
"""
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM, AutoModelForSeq2SeqLM
from peft import PeftModel
from config import MODELS_DIR, FINETUNED_MODEL_PATH

class MedicalLLMService:
    """Medical question answering using fine-tuned Llama model"""
    
    def __init__(self):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        print(f"LLM service using device: {self.device}")
        
        self.model = None
        self.tokenizer = None
        self.is_seq2seq = False
        self._load_model()
    
    def _load_model(self):
        """Load the fine-tuned model"""
        print("Loading medical LLM...")
        
        # Check if fine-tuned model exists
        if FINETUNED_MODEL_PATH.exists():
            print(f"Loading fine-tuned model from {FINETUNED_MODEL_PATH}")
            model_path = FINETUNED_MODEL_PATH
        else:
            print(f"Fine-tuned model not found, using base model")
            model_path = MODELS_DIR / "llama-3.2-3b"
        
        # Load tokenizer
        self.tokenizer = AutoTokenizer.from_pretrained(str(model_path))
        
        # Try to load as causal LM first (Llama), then seq2seq (FLAN-T5)
        try:
            self.model = AutoModelForCausalLM.from_pretrained(
                str(model_path),
                load_in_8bit=True,
                device_map="auto",
                torch_dtype=torch.float16
            )
            self.tokenizer.pad_token = self.tokenizer.eos_token
            self.is_seq2seq = False
            print("✓ Loaded as Causal LM (Llama-style)")
        except Exception as e:
            print(f"Not a causal LM, trying seq2seq model...")
            self.model = AutoModelForSeq2SeqLM.from_pretrained(
                str(model_path),
                torch_dtype=torch.float16
            ).to(self.device)
            self.is_seq2seq = True
            print("✓ Loaded as Seq2Seq LM (FLAN-T5-style)")
        
        print("✓ Model loaded successfully")
    
    def generate_response(self, question: str, max_length: int = 150) -> str:
        """
        Generate medical response for a question
        
        Args:
            question: Medical question in English
            max_length: Maximum response length (default: 150 tokens)
            
        Returns:
            Generated medical response
        """
        if self.is_seq2seq:
            # For seq2seq models like FLAN-T5
            prompt = f"Answer this medical question concisely: {question}"
            
            inputs = self.tokenizer(
                prompt,
                return_tensors="pt",
                truncation=True,
                max_length=512
            ).to(self.device)
            
            with torch.no_grad():
                outputs = self.model.generate(
                    **inputs,
                    max_length=max_length,
                    min_length=20,
                    temperature=0.7,
                    top_p=0.9,
                    top_k=50,
                    do_sample=True,
                    num_beams=4,
                    no_repeat_ngram_size=3,
                    early_stopping=True
                )
            
            response = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
            
        else:
            # For causal LM models like Llama
            prompt = f"### User: {question}\n### Assistant:"
            
            inputs = self.tokenizer(
                prompt,
                return_tensors="pt",
                truncation=True,
                max_length=512
            ).to(self.device)
            
            with torch.no_grad():
                outputs = self.model.generate(
                    **inputs,
                    max_new_tokens=max_length,
                    temperature=0.7,
                    top_p=0.9,
                    do_sample=True,
                    pad_token_id=self.tokenizer.eos_token_id,
                    no_repeat_ngram_size=3
                )
            
            full_response = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
            
            # Extract only the assistant's response
            if "### Assistant:" in full_response:
                response = full_response.split("### Assistant:")[-1].strip()
            else:
                response = full_response.strip()
        
        return response

# Global LLM service instance
llm_service = MedicalLLMService()
