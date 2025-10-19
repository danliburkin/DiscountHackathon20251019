"""
Simple test script to verify API endpoints are working.
Run the server first (uvicorn main:app --reload), then run this script.
"""
import requests
import json
from pathlib import Path

BASE_URL = "http://localhost:8000"

def test_health():
    """Test health check endpoint."""
    print("Testing health check...")
    response = requests.get(f"{BASE_URL}/health")
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    print()


def test_create_session():
    """Test session creation."""
    print("Testing session creation...")
    response = requests.post(f"{BASE_URL}/api/v1/sessions")
    print(f"Status: {response.status_code}")
    data = response.json()
    print(f"Response: {json.dumps(data, indent=2)}")
    print()
    return data.get('session_id')


def test_upload_transactions(session_id, csv_file_path):
    """Test transaction upload."""
    print(f"Testing transaction upload for session {session_id}...")
    
    if not Path(csv_file_path).exists():
        print(f"Error: CSV file not found at {csv_file_path}")
        return
    
    with open(csv_file_path, 'rb') as f:
        files = {'file': ('transactions.csv', f, 'text/csv')}
        response = requests.post(
            f"{BASE_URL}/api/v1/sessions/{session_id}/transactions/upload",
            files=files
        )
    
    print(f"Status: {response.status_code}")
    
    if response.status_code == 201:
        data = response.json()
        print(f"Transaction count: {data['transaction_count']}")
        print(f"Total debits: ₪{data['total_debits']}")
        print(f"Total credits: ₪{data['total_credits']}")
        print(f"Date range: {data['date_range']['start']} to {data['date_range']['end']}")
        print(f"First transaction: {data['transactions'][0]['description']}")
    else:
        print(f"Error: {response.text}")
    print()


def test_get_transactions(session_id):
    """Test transaction retrieval."""
    print(f"Testing transaction retrieval for session {session_id}...")
    response = requests.get(f"{BASE_URL}/api/v1/sessions/{session_id}/transactions")
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        print(f"Retrieved {len(data['transactions'])} transactions")
    else:
        print(f"Error: {response.text}")
    print()


def main():
    """Run all tests."""
    print("=" * 60)
    print("Recon-AI Backend API Tests")
    print("=" * 60)
    print()
    
    try:
        # Test health
        test_health()
        
        # Create session
        session_id = test_create_session()
        
        if not session_id:
            print("Error: Failed to create session")
            return
        
        # Upload transactions
        csv_path = "../sample_data/transactions_sample.csv"
        test_upload_transactions(session_id, csv_path)
        
        # Get transactions
        test_get_transactions(session_id)
        
        print("=" * 60)
        print("All tests completed!")
        print(f"Session ID: {session_id}")
        print("=" * 60)
        
    except requests.exceptions.ConnectionError:
        print("Error: Cannot connect to API server.")
        print("Make sure the server is running: uvicorn main:app --reload")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()

