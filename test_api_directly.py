#!/usr/bin/env python3
"""
Test script to directly test the API endpoints without starting a server
"""

import sys
import traceback
import json
from fastapi.testclient import TestClient

def test_enhanced_query_endpoint():
    """Test enhanced query endpoint directly"""
    try:
        print("🧪 Testing Enhanced Query Endpoint...")
        
        # Import the FastAPI app
        from main import app
        
        # Create test client
        client = TestClient(app)
        
        # Test enhanced query
        test_data = {
            "user_input": "Someone hacked my bank account and transferred money",
            "location": "Mumbai",
            "collect_feedback": False
        }
        
        print(f"📤 Sending request: {test_data}")
        
        response = client.post("/enhanced-query", json=test_data)
        
        print(f"📥 Response status: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Enhanced Query Success!")
            print(f"   Domain: {result.get('domain')}")
            print(f"   Confidence: {result.get('confidence')}")
            print(f"   Timeline Range: {result.get('timeline_range')} (type: {type(result.get('timeline_range'))})")
            print(f"   Estimated Cost: {result.get('estimated_cost')} (type: {type(result.get('estimated_cost'))})")
            print(f"   Complexity Score: {result.get('complexity_score')} (type: {type(result.get('complexity_score'))})")
            print(f"   Process Steps Count: {len(result.get('process_steps', []))}")
            if result.get('process_steps'):
                print(f"   First Step: {result['process_steps'][0]}")
            return True
        else:
            print(f"❌ Enhanced Query Failed: {response.status_code}")
            print(f"   Error: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Enhanced Query Test Error: {e}")
        traceback.print_exc()
        return False

def test_basic_query_endpoint():
    """Test basic query endpoint"""
    try:
        print("🧪 Testing Basic Query Endpoint...")
        
        from main import app
        client = TestClient(app)
        
        test_data = {
            "user_input": "My landlord is not returning my security deposit",
            "location": "Mumbai"
        }
        
        response = client.post("/basic-query", json=test_data)
        
        print(f"📥 Response status: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Basic Query Success!")
            print(f"   Domain: {result.get('domain')}")
            print(f"   Confidence: {result.get('confidence')}")
            return True
        else:
            print(f"❌ Basic Query Failed: {response.status_code}")
            print(f"   Error: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Basic Query Test Error: {e}")
        traceback.print_exc()
        return False

def test_health_endpoint():
    """Test health endpoint"""
    try:
        print("🧪 Testing Health Endpoint...")
        
        from main import app
        client = TestClient(app)
        
        response = client.get("/health")
        
        print(f"📥 Response status: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Health Check Success!")
            print(f"   Status: {result.get('status')}")
            print(f"   Components: {result.get('components')}")
            return True
        else:
            print(f"❌ Health Check Failed: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ Health Check Test Error: {e}")
        traceback.print_exc()
        return False

def main():
    """Run all tests"""
    print("🚀 Direct API Endpoint Testing")
    print("=" * 50)
    
    tests = [
        test_health_endpoint,
        test_basic_query_endpoint,
        test_enhanced_query_endpoint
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
        print("🎉 All API tests passed! The server should work correctly now.")
        return True
    else:
        print("⚠️  Some tests failed. Check the errors above.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
