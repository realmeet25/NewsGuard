#!/usr/bin/env python
"""Audit script to check all imports and syntax"""
import sys
import traceback

def test_backend_imports():
    """Test all backend imports"""
    print("\n=== TESTING BACKEND IMPORTS ===")
    errors = []
    
    tests = [
        ("Flask app", "backend.app"),
        ("Model loader", "backend.utils.model_loader"),
        ("Scorer", "backend.utils.scorer"),
        ("Text processor", "backend.utils.text_processor"),
        ("Analyze routes", "backend.routes.analyze"),
    ]
    
    for name, module in tests:
        try:
            __import__(module)
            print(f"✓ {name}: {module}")
        except Exception as e:
            errors.append(f"✗ {name}: {str(e)}")
            traceback.print_exc()
    
    return errors

if __name__ == "__main__":
    errors = test_backend_imports()
    if errors:
        print("\n=== IMPORT ERRORS FOUND ===")
        for err in errors:
            print(err)
        sys.exit(1)
    else:
        print("\n✓ All imports successful!")
        sys.exit(0)
