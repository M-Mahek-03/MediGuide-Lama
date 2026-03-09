"""
Dataset loader for medical Q&A data
"""
from datasets import load_dataset, Dataset
from pathlib import Path
import json
from config import DATASETS_DIR

def load_medical_datasets():
    """
    Load and prepare medical datasets for training
    
    Returns:
        Combined dataset in instruction format
    """
    print("Loading medical datasets...")
    
    # Load extended medical Q&A data
    dataset_path = DATASETS_DIR / "medical_qa_extended.json"
    
    if dataset_path.exists():
        with open(dataset_path, "r") as f:
            medical_qa_data = json.load(f)
        print(f"✓ Loaded {len(medical_qa_data)} examples from {dataset_path}")
    else:
        # Fallback to sample data
        medical_qa_data = [
            {
                "instruction": "I have fever and headache, what should I do?",
                "response": "Fever and headache can indicate several conditions. It is recommended to rest, stay hydrated, take paracetamol if needed, and consult a doctor if symptoms persist for more than 2-3 days or worsen."
            },
            {
                "instruction": "What are the symptoms of diabetes?",
                "response": "Common symptoms of diabetes include increased thirst, frequent urination, extreme hunger, unexplained weight loss, fatigue, blurred vision, slow-healing sores, and frequent infections. Consult a doctor for proper diagnosis."
            },
            {
                "instruction": "How can I prevent high blood pressure?",
                "response": "To prevent high blood pressure: maintain a healthy weight, exercise regularly, eat a balanced diet low in salt, limit alcohol consumption, avoid smoking, manage stress, and get regular health checkups."
            },
            {
                "instruction": "What should I do for a common cold?",
                "response": "For a common cold: get plenty of rest, stay hydrated, use saline nasal drops, gargle with warm salt water, take over-the-counter pain relievers if needed, and consult a doctor if symptoms worsen or persist beyond a week."
            },
            {
                "instruction": "What are the warning signs of a heart attack?",
                "response": "Warning signs include chest pain or discomfort, shortness of breath, pain in arms/back/neck/jaw, cold sweat, nausea, and lightheadedness. If you experience these symptoms, call emergency services immediately."
            }
        ]
        
        # Save sample dataset
        with open(dataset_path, "w") as f:
            json.dump(medical_qa_data, f, indent=2)
        
        print(f"✓ Created sample dataset at {dataset_path}")
    
    # Convert to HuggingFace dataset format
    dataset = Dataset.from_list(medical_qa_data)
    
    return dataset

def format_instruction(example):
    """
    Format data into instruction-following format for training
    
    Args:
        example: Dataset example
        
    Returns:
        Formatted text
    """
    return {
        "text": f"### User: {example['instruction']}\n### Assistant: {example['response']}"
    }

def prepare_training_data():
    """
    Prepare and format training data
    
    Returns:
        Formatted dataset ready for training
    """
    dataset = load_medical_datasets()
    
    # Format for instruction tuning
    formatted_dataset = dataset.map(format_instruction)
    
    print(f"✓ Prepared {len(formatted_dataset)} training examples")
    
    return formatted_dataset

if __name__ == "__main__":
    print("=" * 60)
    print("Mediguide AI - Dataset Loader")
    print("=" * 60)
    
    dataset = prepare_training_data()
    
    print("\nSample formatted example:")
    print(dataset[0]["text"])
    
    print("\n" + "=" * 60)
    print("Dataset preparation complete!")
    print("=" * 60)
