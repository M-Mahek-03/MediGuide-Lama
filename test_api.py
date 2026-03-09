"""
Test script for Mediguide AI API
"""
import requests
import json

# Configuration
API_URL = "http://localhost:8000"
API_KEY = "your_secure_api_key_here"

def test_health():
    """Test health endpoint"""
    print("Testing /health endpoint...")
    response = requests.get(f"{API_URL}/health")
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}\n")

def test_languages():
    """Test languages endpoint"""
    print("Testing /languages endpoint...")
    response = requests.get(f"{API_URL}/languages")
    print(f"Status: {response.status_code}")
    print(f"Supported languages: {len(response.json()['supported_languages'])}\n")

def test_chat(message, language="auto"):
    """Test chat endpoint"""
    print(f"Testing /chat with message: '{message}'")
    
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    
    data = {
        "message": message,
        "language": language
    }
    
    response = requests.post(
        f"{API_URL}/chat",
        headers=headers,
        json=data
    )
    
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        result = response.json()
        print(f"Detected Language: {result.get('detected_language', 'N/A')}")
        print(f"Response Language: {result['language']}")
        print(f"Answer: {result['answer']}\n")
    else:
        print(f"Error: {response.text}\n")

def test_invalid_api_key():
    """Test with invalid API key"""
    print("Testing with invalid API key...")
    
    headers = {
        "Authorization": "Bearer invalid_key",
        "Content-Type": "application/json"
    }
    
    data = {
        "message": "Test message",
        "language": "en"
    }
    
    response = requests.post(
        f"{API_URL}/chat",
        headers=headers,
        json=data
    )
    
    print(f"Status: {response.status_code}")
    print(f"Expected 401 Unauthorized\n")

if __name__ == "__main__":
    print("=" * 60)
    print("Mediguide AI - API Test Suite")
    print("=" * 60)
    print()
    
    try:
        # Test basic endpoints
        test_health()
        test_languages()
        
        # Test chat with English
        test_chat("What are the symptoms of diabetes?", "en")
        
        # Test chat with auto-detection
        test_chat("I have fever and headache, what should I do?")
        
        # Test invalid API key
        test_invalid_api_key()
        
        print("=" * 60)
        print("All tests completed!")
        print("=" * 60)
        
    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to API server")
        print("Make sure the server is running: python api_server.py")
    except Exception as e:
        print(f"Error: {e}")
