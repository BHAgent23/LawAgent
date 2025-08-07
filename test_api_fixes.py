#!/usr/bin/env python3
"""
Test script to verify API fixes
"""

import sys
import traceback

def test_basic_agent():
    """Test basic agent functionality"""
    try:
        print("🧪 Testing Basic Agent...")
        from legal_agent import create_legal_agent, LegalQueryInput
        
        agent = create_legal_agent()
        query = LegalQueryInput(user_input="My landlord won't return deposit")
        response = agent.process_query(query)
        
        print(f"✅ Basic Agent: Domain={response.domain}, Confidence={response.confidence:.2f}")
        return True
    except Exception as e:
        print(f"❌ Basic Agent Error: {e}")
        traceback.print_exc()
        return False

def test_adaptive_agent():
    """Test adaptive agent functionality"""
    try:
        print("🧪 Testing Adaptive Agent...")
        from adaptive_legal_agent import create_adaptive_legal_agent
        from legal_agent import LegalQueryInput
        
        agent = create_adaptive_legal_agent()
        query = LegalQueryInput(user_input="My boss is not giving salary", feedback=None)
        response = agent.process_query_with_learning(query)
        
        print(f"✅ Adaptive Agent: Domain={response.domain}, Confidence={response.confidence:.2f}")
        return True
    except Exception as e:
        print(f"❌ Adaptive Agent Error: {e}")
        traceback.print_exc()
        return False

def test_enhanced_agent():
    """Test enhanced agent functionality"""
    try:
        print("🧪 Testing Enhanced Agent...")
        from working_enhanced_agent import create_working_enhanced_agent
        
        agent = create_working_enhanced_agent()
        response = agent.process_query("Someone robbed my house")
        
        print(f"✅ Enhanced Agent: Domain={response.domain}, Confidence={response.confidence:.2f}")
        
        # Test feedback
        agent.process_feedback("Someone robbed my house", response.domain, response.confidence, "helpful")
        print("✅ Enhanced Agent Feedback: Works")
        
        # Test system status
        status = agent.get_system_status()
        print(f"✅ Enhanced Agent Status: {status}")
        
        return True
    except Exception as e:
        print(f"❌ Enhanced Agent Error: {e}")
        traceback.print_exc()
        return False

def test_main_imports():
    """Test main.py imports"""
    try:
        print("🧪 Testing Main.py Imports...")
        from main import app
        print("✅ Main.py imports successfully")
        return True
    except Exception as e:
        print(f"❌ Main.py Import Error: {e}")
        traceback.print_exc()
        return False

def main():
    """Run all tests"""
    print("🚀 Legal Agent API Fix Verification")
    print("=" * 50)
    
    tests = [
        test_basic_agent,
        test_adaptive_agent, 
        test_enhanced_agent,
        test_main_imports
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
        print("🎉 All tests passed! API should work correctly now.")
        return True
    else:
        print("⚠️  Some tests failed. Check the errors above.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
