#!/usr/bin/env python
"""Test Flask app import and startup"""
import os
import sys

# Set Flask env for development
os.environ.setdefault('FLASK_ENV', 'development')
os.environ.setdefault('MODEL_VARIANT', 'hybrid')
os.environ.setdefault('FRONTEND_ORIGIN', 'http://localhost:5173')
os.environ.setdefault('PORT', '5000')

try:
    from app import create_app
    print("✓ Flask app imported successfully")
    
    app = create_app()
    print("✓ Flask app created successfully")
    
    # Test if routes are registered
    routes = [rule.rule for rule in app.url_map.iter_rules()]
    print(f"✓ Registered routes: {len(routes)}")
    for route in sorted(routes):
        if 'api' in route or 'health' in route or 'analyze' in route:
            print(f"  - {route}")
    
    # Test health endpoint
    with app.test_client() as client:
        response = client.get('/api/health')
        if response.status_code == 200:
            print(f"✓ Health endpoint works: {response.json}")
        else:
            print(f"✗ Health endpoint failed: {response.status_code}")
    
except Exception as e:
    import traceback
    print(f"✗ Error: {str(e)}")
    traceback.print_exc()
    sys.exit(1)
