#!/usr/bin/env python3
"""
Simple API test script using requests
Run this after starting the server with: uvicorn main:app --reload
"""

import requests
import json

BASE_URL = "http://127.0.0.1:8000"

def test_all_endpoints():
    """Test all API endpoints"""
    
    print("🚀 Testing Legal Agent API")
    print("=" * 50)
    
    # 1. Health Check
    print("1. Health Check:")
    try:
        response = requests.get(f"{BASE_URL}/health")
        print(f"   Status: {response.status_code}")
        if response.status_code == 200:
            result = response.json()
            print(f"   Health: {result.get('status')}")
    except Exception as e:
        print(f"   Error: {e}")
    
    print()
    
    # 2. Basic Query
    print("2. Basic Query:")
    try:
        data = {
            "user_input": "My landlord is not returning my security deposit",
            "location": "Mumbai"
        }
        response = requests.post(f"{BASE_URL}/basic-query", json=data)
        print(f"   Status: {response.status_code}")
        if response.status_code == 200:
            result = response.json()
            print(f"   Domain: {result.get('domain')}")
            print(f"   Confidence: {result.get('confidence'):.2f}")
        else:
            print(f"   Error: {response.text}")
    except Exception as e:
        print(f"   Error: {e}")
    
    print()
    
    # 3. Enhanced Query
    print("3. Enhanced Query:")
    try:
        data = {
            "user_input": "Someone hacked my bank account and transferred money",
            "location": "Mumbai",
            "collect_feedback": False
        }
        response = requests.post(f"{BASE_URL}/enhanced-query", json=data)
        print(f"   Status: {response.status_code}")
        if response.status_code == 200:
            result = response.json()
            print(f"   Domain: {result.get('domain')}")
            print(f"   Confidence: {result.get('confidence'):.2f}")
            print(f"   Timeline Range: {result.get('timeline_range')}")
            print(f"   Estimated Cost: {result.get('estimated_cost')}")
            print(f"   Complexity Score: {result.get('complexity_score')}")
            print(f"   Process Steps: {len(result.get('process_steps', []))} steps")
        else:
            print(f"   Error: {response.text}")
    except Exception as e:
        print(f"   Error: {e}")
    
    print()
    
    # 4. Feedback
    print("4. Feedback Submission:")
    try:
        data = {
            "query": "Someone hacked my bank account",
            "domain": "cyber_crime",
            "confidence": 0.85,
            "feedback": "helpful",
            "session_id": "test-session"
        }
        response = requests.post(f"{BASE_URL}/feedback", json=data)
        print(f"   Status: {response.status_code}")
        if response.status_code == 200:
            result = response.json()
            print(f"   Message: {result.get('message')}")
            print(f"   Learning Applied: {result.get('learning_applied')}")
        else:
            print(f"   Error: {response.text}")
    except Exception as e:
        print(f"   Error: {e}")
    
    print()
    
    # 5. Stats
    print("5. Statistics:")
    try:
        response = requests.get(f"{BASE_URL}/stats")
        print(f"   Status: {response.status_code}")
        if response.status_code == 200:
            result = response.json()
            print(f"   Total Queries: {result.get('total_queries')}")
            print(f"   Enhanced Features: {result.get('enhanced_features_enabled')}")
        else:
            print(f"   Error: {response.text}")
    except Exception as e:
        print(f"   Error: {e}")
    
    print()
    print("=" * 50)
    print("🎉 API Testing Complete!")
    print("📖 Visit http://127.0.0.1:8000/docs for interactive API documentation")

if __name__ == "__main__":
    test_all_endpoints()
