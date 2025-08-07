#!/usr/bin/env python3
"""
Test script to test the live API server
"""

import requests
import json
import time
import sys

BASE_URL = "http://127.0.0.1:8000"

def wait_for_server(max_attempts=10):
    """Wait for server to be ready"""
    for i in range(max_attempts):
        try:
            response = requests.get(f"{BASE_URL}/health", timeout=2)
            if response.status_code == 200:
                print(f"✅ Server is ready after {i+1} attempts")
                return True
        except requests.exceptions.RequestException:
            print(f"⏳ Waiting for server... attempt {i+1}/{max_attempts}")
            time.sleep(2)
    
    print("❌ Server not ready after maximum attempts")
    return False

def test_health():
    """Test health endpoint"""
    try:
        print("🧪 Testing Health Endpoint...")
        response = requests.get(f"{BASE_URL}/health")
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Health: {result.get('status')}")
            print(f"   Components: {result.get('components')}")
            return True
        else:
            print(f"❌ Health failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Health error: {e}")
        return False

def test_basic_query():
    """Test basic query"""
    try:
        print("🧪 Testing Basic Query...")
        data = {
            "user_input": "My landlord is not returning my security deposit",
            "location": "Mumbai"
        }
        
        response = requests.post(f"{BASE_URL}/basic-query", json=data)
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Basic Query: {result.get('domain')} (confidence: {result.get('confidence'):.2f})")
            return True
        else:
            print(f"❌ Basic Query failed: {response.status_code}")
            print(f"   Error: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Basic Query error: {e}")
        return False

def test_enhanced_query():
    """Test enhanced query"""
    try:
        print("🧪 Testing Enhanced Query...")
        data = {
            "user_input": "Someone hacked my bank account and transferred money",
            "location": "Mumbai",
            "collect_feedback": False
        }
        
        response = requests.post(f"{BASE_URL}/enhanced-query", json=data)
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Enhanced Query: {result.get('domain')} (confidence: {result.get('confidence'):.2f})")
            print(f"   Timeline Range: {result.get('timeline_range')} (type: {type(result.get('timeline_range'))})")
            print(f"   Estimated Cost: {result.get('estimated_cost')} (type: {type(result.get('estimated_cost'))})")
            print(f"   Complexity Score: {result.get('complexity_score')} (type: {type(result.get('complexity_score'))})")
            print(f"   Process Steps: {len(result.get('process_steps', []))} steps")
            if result.get('process_steps'):
                print(f"   First Step: {result['process_steps'][0]}")
            return True
        else:
            print(f"❌ Enhanced Query failed: {response.status_code}")
            print(f"   Error: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Enhanced Query error: {e}")
        return False

def test_feedback():
    """Test feedback submission"""
    try:
        print("🧪 Testing Feedback...")
        data = {
            "query": "Someone hacked my bank account",
            "domain": "cyber_crime",
            "confidence": 0.85,
            "feedback": "helpful",
            "session_id": "test-session"
        }
        
        response = requests.post(f"{BASE_URL}/feedback", json=data)
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Feedback: {result.get('message')}")
            print(f"   Learning Applied: {result.get('learning_applied')}")
            return True
        else:
            print(f"❌ Feedback failed: {response.status_code}")
            print(f"   Error: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Feedback error: {e}")
        return False

def test_stats():
    """Test stats endpoint"""
    try:
        print("🧪 Testing Stats...")
        response = requests.get(f"{BASE_URL}/stats")
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Stats: {result.get('total_queries')} queries processed")
            return True
        else:
            print(f"❌ Stats failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Stats error: {e}")
        return False

def main():
    """Run all tests"""
    print("🚀 Live API Testing")
    print("=" * 50)
    
    # Wait for server
    if not wait_for_server():
        print("❌ Server not available. Make sure to start it with: uvicorn main:app --reload")
        return False
    
    tests = [
        test_health,
        test_basic_query,
        test_enhanced_query,
        test_feedback,
        test_stats
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        try:
            if test():
                passed += 1
            print()
        except Exception as e:
            print(f"❌ Test failed with exception: {e}")
            print()
    
    print("=" * 50)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All API tests passed! The enhanced response format is working correctly.")
        return True
    else:
        print("⚠️  Some tests failed. Check the errors above.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
