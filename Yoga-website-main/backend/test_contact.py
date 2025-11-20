"""
Test script to verify the /contact endpoint works and sends messages to Telegram.
Run this after starting the Flask server (python app.py)
"""

import requests
import json

# Backend URL
BACKEND_URL = "http://localhost:5000"

def test_contact_endpoint():
    """Test the contact form endpoint"""
    
    # Test data
    test_payload = {
        "name": "Test User",
        "email": "test@example.com",
        "message": "This is a test message from the contact form!"
    }
    
    print("=" * 60)
    print("Testing Contact Form Submission")
    print("=" * 60)
    print(f"\nSending request to: {BACKEND_URL}/contact")
    print(f"Payload: {json.dumps(test_payload, indent=2)}")
    
    try:
        # Send POST request to backend
        response = requests.post(
            f"{BACKEND_URL}/contact",
            json=test_payload,
            headers={"Content-Type": "application/json"}
        )
        
        print(f"\nResponse Status Code: {response.status_code}")
        print(f"Response Body: {json.dumps(response.json(), indent=2)}")
        
        if response.status_code == 200:
            print("\n✓ SUCCESS: Message sent successfully!")
            print("  → Check your Telegram chat to confirm message was received")
        else:
            print("\n✗ FAILED: Backend returned an error")
            print("  → Check backend logs for more details")
            
    except requests.exceptions.ConnectionError:
        print("\n✗ ERROR: Could not connect to backend!")
        print("  → Make sure Flask server is running: python app.py")
    except Exception as e:
        print(f"\n✗ ERROR: {str(e)}")

def test_backend_health():
    """Test if backend is running"""
    print("=" * 60)
    print("Checking Backend Health")
    print("=" * 60)
    
    try:
        response = requests.get(f"{BACKEND_URL}/")
        print(f"\n✓ Backend is running!")
        print(f"Response: {response.json()}")
        return True
    except requests.exceptions.ConnectionError:
        print("\n✗ Backend is NOT running!")
        print("  Start it with: python app.py")
        return False
    except Exception as e:
        print(f"\n✗ Error: {str(e)}")
        return False

if __name__ == "__main__":
    # First check if backend is running
    if test_backend_health():
        # If backend is running, test the contact endpoint
        test_contact_endpoint()
    
    print("\n" + "=" * 60)
