#!/usr/bin/env python3
"""
Backend Server Test Suite
Tests all critical endpoints to verify the server is working
"""

import requests
import time
import sys

BASE_URL = "http://localhost:8000"

def print_test(message):
    """Print test message"""
    print(f"\n{'='*60}")
    print(f"TEST: {message}")
    print('='*60)

def test_health_check():
    """Test the health check endpoint"""
    print_test("Health Check Endpoint")
    try:
        response = requests.get(f"{BASE_URL}/health", timeout=5)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
        
        if response.status_code == 200:
            data = response.json()
            if data.get("status") == "healthy":
                print("[PASS] Health check successful")
                return True
        
        print("[FAIL] Health check failed")
        return False
    except Exception as e:
        print(f"[FAIL] {e}")
        return False

def test_root_endpoint():
    """Test the root endpoint"""
    print_test("Root Endpoint")
    try:
        response = requests.get(f"{BASE_URL}/", timeout=5)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
        
        if response.status_code == 200:
            print("[PASS] Root endpoint accessible")
            return True
        
        print("[FAIL] Root endpoint failed")
        return False
    except Exception as e:
        print(f"[FAIL] {e}")
        return False

def test_insights_endpoint():
    """Test the insights generation endpoint"""
    print_test("Insights Generation Endpoint")
    try:
        session_id = "test-session-123"
        response = requests.post(
            f"{BASE_URL}/api/v1/sessions/{session_id}/insights/generate",
            timeout=10
        )
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"Response keys: {list(data.keys())}")
            
            # Check required fields
            required_fields = ['executive_summary', 'cash_flow_analysis', 
                             'spending_analysis', 'recommendations']
            missing_fields = [f for f in required_fields if f not in data]
            
            if not missing_fields:
                print("[PASS] Insights endpoint working")
                return True
            else:
                print(f"[FAIL] Missing fields: {missing_fields}")
                return False
        
        print("[FAIL] Insights endpoint failed")
        return False
    except Exception as e:
        print(f"[FAIL] {e}")
        return False

def test_cors_headers():
    """Test CORS headers are properly set"""
    print_test("CORS Headers")
    try:
        response = requests.options(
            f"{BASE_URL}/health",
            headers={'Origin': 'http://localhost:5173'},
            timeout=5
        )
        print(f"Status Code: {response.status_code}")
        print(f"CORS Headers: {dict(response.headers)}")
        
        if 'access-control-allow-origin' in response.headers:
            print("[PASS] CORS headers present")
            return True
        
        print("[FAIL] CORS headers missing")
        return False
    except Exception as e:
        print(f"[FAIL] {e}")
        return False

def run_all_tests():
    """Run all tests"""
    print("\n" + "="*60)
    print("BACKEND SERVER TEST SUITE")
    print("="*60)
    print(f"Testing server at: {BASE_URL}")
    
    # Wait a moment for server to be ready
    print("\nWaiting for server to be ready...")
    time.sleep(2)
    
    tests = [
        test_health_check,
        test_root_endpoint,
        test_insights_endpoint,
        test_cors_headers
    ]
    
    results = []
    for test in tests:
        result = test()
        results.append(result)
        time.sleep(0.5)
    
    # Summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    passed = sum(results)
    total = len(results)
    print(f"Passed: {passed}/{total}")
    print(f"Failed: {total - passed}/{total}")
    
    if passed == total:
        print("\n[SUCCESS] ALL TESTS PASSED!")
        return 0
    else:
        print(f"\n[ERROR] SOME TESTS FAILED ({total - passed} failures)")
        return 1

if __name__ == "__main__":
    sys.exit(run_all_tests())

