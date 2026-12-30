#!/usr/bin/env python3
"""
Test script for custom system prompt functionality
This demonstrates how the prompt loader works with variables
"""

import sys
import os

# Add application directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), "application"))

from application.prompt_loader import SystemPromptLoader

def test_prompt_loader():
    """Test the system prompt loader with different configurations"""
    
    print("🧪 TESTING SYSTEM PROMPT LOADER")
    print("=" * 60)
    
    # Test 1: Basic prompt loading
    print("\n1️⃣ BASIC PROMPT LOADING:")
    loader = SystemPromptLoader()
    basic_prompt = loader.load_prompt()
    print(f"Prompt length: {len(basic_prompt)} characters")
    print(f"First 200 chars: {basic_prompt[:200]}...")
    
    # Test 2: Custom variables
    print("\n2️⃣ CUSTOM VARIABLES:")
    custom_vars = {
        "RESEARCH_FOCUS": "Quantum Computing and AI",
        "USER_PREFERENCE": "Mathematical proofs and detailed derivations"
    }
    
    loader.set_variables(custom_vars)
    custom_prompt = loader.load_prompt()
    print(f"Variables set: {list(custom_vars.keys())}")
    print(f"Prompt length: {len(custom_prompt)} characters")
    
    # Test 3: Runtime variables
    print("\n3️⃣ RUNTIME VARIABLES:")
    runtime_vars = {"RESEARCH_FOCUS": "Machine Learning Ethics"}
    runtime_prompt = loader.load_prompt(custom_variables=runtime_vars)
    print(f"Runtime override: {list(runtime_vars.keys())}")
    
    # Test 4: Preview full prompt
    print("\n4️⃣ FULL PROMPT PREVIEW:")
    loader.preview_prompt(runtime_vars)
    
    # Test 5: Fallback behavior
    print("\n5️⃣ TESTING FALLBACK BEHAVIOR:")
    fallback_loader = SystemPromptLoader(prompt_file="nonexistent.txt")
    fallback_prompt = fallback_loader.load_prompt()
    print(f"Fallback prompt length: {len(fallback_prompt)} characters")
    
    print("\n✅ ALL TESTS COMPLETED!")

if __name__ == "__main__":
    test_prompt_loader()