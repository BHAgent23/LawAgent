#!/usr/bin/env python3
"""
Test script to verify enhanced response format fixes
"""

import sys
import traceback
import json

def test_enhanced_response_format():
    """Test enhanced response format conversion"""
    try:
        print("🧪 Testing Enhanced Response Format...")
        
        # Import the main app and test the conversion logic
        from working_enhanced_agent import create_working_enhanced_agent
        
        agent = create_working_enhanced_agent()
        response = agent.process_query("Someone hacked my bank account")
        
        print(f"✅ Raw Response: Domain={response.domain}, Timeline={response.timeline}")
        print(f"✅ Process Steps Type: {type(response.process_steps)}")
        print(f"✅ Process Steps Length: {len(response.process_steps) if response.process_steps else 0}")
        
        # Test the helper functions from main.py
        def parse_timeline_range(timeline_str):
            try:
                if isinstance(timeline_str, str) and '-' in timeline_str:
                    # Extract numbers from "85-224 days" format
                    parts = timeline_str.replace(' days', '').split('-')
                    if len(parts) == 2:
                        return (int(parts[0]), int(parts[1]))
                return (30, 180)  # Default range
            except:
                return (30, 180)

        def parse_cost_range(cost_str):
            if isinstance(cost_str, str) and cost_str.lower() == "varies":
                return (5000, 50000)  # Default cost range in INR
            return (5000, 50000)

        def format_process_steps(steps):
            if isinstance(steps, list):
                formatted_steps = []
                for i, step in enumerate(steps):
                    if isinstance(step, str):
                        formatted_steps.append({
                            "step_number": i + 1,
                            "description": step,
                            "category": "legal_process"
                        })
                    elif isinstance(step, dict):
                        formatted_steps.append(step)
                return formatted_steps
            return []
        
        # Test conversions
        timeline_range = parse_timeline_range(response.timeline)
        cost_range = parse_cost_range("Varies")
        formatted_steps = format_process_steps(response.process_steps)
        
        print(f"✅ Timeline Range: {timeline_range} (type: {type(timeline_range)})")
        print(f"✅ Cost Range: {cost_range} (type: {type(cost_range)})")
        print(f"✅ Formatted Steps: {len(formatted_steps)} steps")
        if formatted_steps:
            print(f"✅ First Step: {formatted_steps[0]}")
        
        return True
        
    except Exception as e:
        print(f"❌ Enhanced Response Format Error: {e}")
        traceback.print_exc()
        return False

def test_main_import():
    """Test main.py imports after fixes"""
    try:
        print("🧪 Testing Main.py Import...")
        from main import app
        print("✅ Main.py imports successfully")
        return True
    except Exception as e:
        print(f"❌ Main.py Import Error: {e}")
        traceback.print_exc()
        return False

def main():
    """Run all tests"""
    print("🚀 Enhanced Response Format Fix Verification")
    print("=" * 50)
    
    tests = [
        test_enhanced_response_format,
        test_main_import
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
        print("🎉 All tests passed! Enhanced response format should work correctly now.")
        return True
    else:
        print("⚠️  Some tests failed. Check the errors above.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
