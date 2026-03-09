"""
Script to improve model responses by adjusting generation parameters
"""
from llm_service import llm_service

def test_improved_generation():
    """Test the model with improved generation parameters"""
    
    test_questions = [
        "What are the symptoms of diabetes?",
        "I have fever and headache, what should I do?",
        "How can I prevent high blood pressure?",
        "What should I do for a common cold?",
    ]
    
    print("=" * 60)
    print("Testing Improved Response Generation")
    print("=" * 60)
    
    for question in test_questions:
        print(f"\nQuestion: {question}")
        print("-" * 60)
        
        # Generate response with improved parameters
        response = llm_service.generate_response(
            question,
            max_length=200  # Limit response length
        )
        
        print(f"Answer: {response}")
        print()

if __name__ == "__main__":
    test_improved_generation()
