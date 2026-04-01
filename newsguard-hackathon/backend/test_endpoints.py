#!/usr/bin/env python
"""Test the analyze endpoint"""
import os
import json

os.environ.setdefault('FLASK_ENV', 'development')
os.environ.setdefault('MODEL_VARIANT', 'hybrid')
os.environ.setdefault('FRONTEND_ORIGIN', 'http://localhost:5173')

from app import create_app

app = create_app()

test_cases = [
    {
        "name": "Valid text",
        "data": {"text": "This is a sample news article about politics. Scientists have discovered a new cure for diseases.", "mode": "hybrid"},
        "expected_code": 200
    },
    {
        "name": "Empty text",
        "data": {"text": "", "mode": "hybrid"},
        "expected_code": 400
    },
    {
        "name": "Too short text",
        "data": {"text": "Short", "mode": "hybrid"},
        "expected_code": 400
    },
    {
        "name": "Invalid mode",
        "data": {"text": "This is a sample news article about politics. Scientists have discovered a new cure for diseases.", "mode": "invalid"},
        "expected_code": 503  # Should fail when model not found
    }
]

print("\n=== API ENDPOINT TESTS ===\n")

with app.test_client() as client:
    for test in test_cases:
        try:
            response = client.post('/api/analyze', 
                                 json=test['data'],
                                 content_type='application/json')
            
            status = "[PASS]" if response.status_code == test['expected_code'] else "[FAIL]"
            print(f"{status} {test['name']}")
            print(f"   Status: {response.status_code} (expected {test['expected_code']})")
            
            try:
                data = response.json
                # Show top-level keys if successful
                if response.status_code == 200:
                    print(f"   Response keys: {list(data.keys())}")
                else:
                    # Show error
                    if 'error' in data:
                        print(f"   Error: {data['error'][:60]}...")
            except:
                print(f"   Response: {response.text[:100]}")
        except Exception as e:
            print(f"[FAIL] {test['name']}: {str(e)}")
        print()
