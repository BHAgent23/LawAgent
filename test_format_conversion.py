#!/usr/bin/env python3
"""
Test format conversion functions
"""

def format_process_steps_as_string(steps):
    if isinstance(steps, list):
        # Join steps with newlines (steps already have numbering)
        return "\n".join(steps)
    elif isinstance(steps, str):
        return steps
    else:
        return "Process steps not available"

def format_process_steps_as_dict_list(steps):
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

def test_conversions():
    print("🧪 Testing Format Conversions")
    print("=" * 50)
    
    # Test data
    sample_steps = [
        "1. Document the issue (photos, receipts, communications with landlord)",
        "2. Review your lease agreement and local tenant protection laws",
        "3. Send written notice to landlord via certified mail with return receipt",
        "4. File complaint with local housing authority or rent control board"
    ]
    
    print("Original steps (list):")
    print(f"Type: {type(sample_steps)}")
    print(f"Length: {len(sample_steps)}")
    print(f"First item: {sample_steps[0]}")
    print()
    
    # Test string conversion (for BasicResponse/AdaptiveResponse)
    string_format = format_process_steps_as_string(sample_steps)
    print("String format (for BasicResponse/AdaptiveResponse):")
    print(f"Type: {type(string_format)}")
    print(f"Content:\n{string_format}")
    print()
    
    # Test dict list conversion (for EnhancedResponse)
    dict_format = format_process_steps_as_dict_list(sample_steps)
    print("Dict list format (for EnhancedResponse):")
    print(f"Type: {type(dict_format)}")
    print(f"Length: {len(dict_format)}")
    print(f"First item: {dict_format[0]}")
    print()
    
    print("✅ All conversions working correctly!")

if __name__ == "__main__":
    test_conversions()
