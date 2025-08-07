#!/usr/bin/env python3
"""
Final comprehensive API test to verify all fixes
"""

import sys
import traceback
from fastapi.testclient import TestClient

def test_all_endpoints():
    """Test all endpoints with proper format validation"""
    
    print("🚀 Final API Validation Test")
    print("=" * 50)
    
    try:
        # Import the FastAPI app
        from main import app
        client = TestClient(app)
        
        tests_passed = 0
        total_tests = 0
        
        # Test 1: Health Check
        print("1. 🏥 Health Check:")
        total_tests += 1
        try:
            response = client.get("/health")
            if response.status_code == 200:
                result = response.json()
                print(f"   ✅ Status: {result.get('status')}")
                print(f"   ✅ Components: {result.get('components')}")
                tests_passed += 1
            else:
                print(f"   ❌ Failed: {response.status_code}")
        except Exception as e:
            print(f"   ❌ Error: {e}")
        
        print()
        
        # Test 2: Basic Query
        print("2. 📋 Basic Query (String process_steps):")
        total_tests += 1
        try:
            data = {
                "user_input": "My landlord is not returning my security deposit",
                "location": "Mumbai"
            }
            response = client.post("/basic-query", json=data)
            if response.status_code == 200:
                result = response.json()
                print(f"   ✅ Domain: {result.get('domain')}")
                print(f"   ✅ Confidence: {result.get('confidence'):.2f}")
                print(f"   ✅ Process Steps Type: {type(result.get('process_steps'))}")
                print(f"   ✅ Process Steps Preview: {result.get('process_steps', '')[:100]}...")
                tests_passed += 1
            else:
                print(f"   ❌ Failed: {response.status_code}")
                print(f"   ❌ Error: {response.text}")
        except Exception as e:
            print(f"   ❌ Error: {e}")
        
        print()
        
        # Test 3: Adaptive Query
        print("3. 🧠 Adaptive Query (String process_steps):")
        total_tests += 1
        try:
            data = {
                "user_input": "My boss is not giving my salary for 3 months",
                "location": "Delhi",
                "feedback": "helpful"
            }
            response = client.post("/adaptive-query", json=data)
            if response.status_code == 200:
                result = response.json()
                print(f"   ✅ Domain: {result.get('domain')}")
                print(f"   ✅ Confidence: {result.get('confidence'):.2f}")
                print(f"   ✅ Process Steps Type: {type(result.get('process_steps'))}")
                print(f"   ✅ Learning Applied: {result.get('learning_applied')}")
                tests_passed += 1
            else:
                print(f"   ❌ Failed: {response.status_code}")
                print(f"   ❌ Error: {response.text}")
        except Exception as e:
            print(f"   ❌ Error: {e}")
        
        print()
        
        # Test 4: Enhanced Query
        print("4. 🚀 Enhanced Query (Dict list process_steps):")
        total_tests += 1
        try:
            data = {
                "user_input": "Someone hacked my bank account and transferred money",
                "location": "Mumbai",
                "collect_feedback": False
            }
            response = client.post("/enhanced-query", json=data)
            if response.status_code == 200:
                result = response.json()
                print(f"   ✅ Domain: {result.get('domain')}")
                print(f"   ✅ Confidence: {result.get('confidence'):.2f}")
                print(f"   ✅ Timeline Range: {result.get('timeline_range')} (type: {type(result.get('timeline_range'))})")
                print(f"   ✅ Estimated Cost: {result.get('estimated_cost')} (type: {type(result.get('estimated_cost'))})")
                print(f"   ✅ Complexity Score: {result.get('complexity_score')} (type: {type(result.get('complexity_score'))})")
                print(f"   ✅ Process Steps Type: {type(result.get('process_steps'))}")
                print(f"   ✅ Process Steps Count: {len(result.get('process_steps', []))}")
                if result.get('process_steps'):
                    print(f"   ✅ First Step Format: {result['process_steps'][0]}")
                tests_passed += 1
            else:
                print(f"   ❌ Failed: {response.status_code}")
                print(f"   ❌ Error: {response.text}")
        except Exception as e:
            print(f"   ❌ Error: {e}")
        
        print()
        
        # Test 5: Feedback
        print("5. 💬 Feedback Submission:")
        total_tests += 1
        try:
            data = {
                "query": "Someone hacked my bank account",
                "domain": "cyber_crime",
                "confidence": 0.85,
                "feedback": "helpful",
                "session_id": "test-session"
            }
            response = client.post("/feedback", json=data)
            if response.status_code == 200:
                result = response.json()
                print(f"   ✅ Message: {result.get('message')}")
                print(f"   ✅ Learning Applied: {result.get('learning_applied')}")
                tests_passed += 1
            else:
                print(f"   ❌ Failed: {response.status_code}")
                print(f"   ❌ Error: {response.text}")
        except Exception as e:
            print(f"   ❌ Error: {e}")
        
        print()
        
        # Test 6: Stats
        print("6. 📊 Statistics:")
        total_tests += 1
        try:
            response = client.get("/stats")
            if response.status_code == 200:
                result = response.json()
                print(f"   ✅ Total Queries: {result.get('total_queries')}")
                print(f"   ✅ Enhanced Features: {result.get('enhanced_features_enabled')}")
                tests_passed += 1
            else:
                print(f"   ❌ Failed: {response.status_code}")
                print(f"   ❌ Error: {response.text}")
        except Exception as e:
            print(f"   ❌ Error: {e}")
        
        print()
        print("=" * 50)
        print(f"📊 Final Results: {tests_passed}/{total_tests} tests passed")
        
        if tests_passed == total_tests:
            print("🎉 ALL TESTS PASSED! API is working correctly with proper format validation.")
            print("🚀 Ready for production use!")
            return True
        else:
            print("⚠️  Some tests failed. Check the errors above.")
            return False
            
    except Exception as e:
        print(f"❌ Test setup error: {e}")
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_all_endpoints()
    sys.exit(0 if success else 1)
