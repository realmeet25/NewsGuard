#!/usr/bin/env python
"""Quick audit of codebase without heavy deps"""
import sys
import os
from pathlib import Path

# Add backend to path
sys.path.insert(0, str(Path(__file__).parent / "backend"))

print("\n=== FILE-LEVEL SYNTAX CHECK ===")
print("\nScanning Python files for syntax...")

issues = []
backend_dir = Path(__file__).parent / "backend"

for py_file in backend_dir.rglob("*.py"):
    try:
        with open(py_file, 'r', encoding='utf-8') as f:
            code = f.read()
        compile(code, str(py_file), 'exec')
        print(f"✓ {py_file.relative_to(backend_dir)}")
    except SyntaxError as e:
        issues.append(f"✗ {py_file.relative_to(backend_dir)}: Line {e.lineno}: {e.msg}")
        print(f"✗ {py_file.relative_to(backend_dir)}: {e.msg}")

print("\n=== DATA FILES CHECK ===")
data_dir = backend_dir / "data"
for data_file in ["keywords.json", "trusted_sources.json"]:
    path = data_dir / data_file
    if path.exists():
        try:
            import json
            with open(path) as f:
                json.load(f)
            print(f"✓ {data_file}: Valid JSON")
        except Exception as e:
            issues.append(f"✗ {data_file}: {str(e)}")
            print(f"✗ {data_file}: {str(e)}")
    else:
        issues.append(f"✗ {data_file}: File not found")
        print(f"✗ {data_file}: File not found")

print("\n=== MODEL FILES CHECK ===")
models_dir = backend_dir / "models"
required_models = [
    ("Kaggle", ["fake_news_model.pkl", "tfidf_vectorizer.pkl"]),
    ("LIAR", ["liar/fake_news_model.pkl", "liar/tfidf_vectorizer.pkl"]),
]

for model_name, files in required_models:
    missing = [f for f in files if not (models_dir / f).exists()]
    if missing:
        print(f"⚠️  {model_name}: Missing {', '.join(missing)}")
        issues.append(f"MODEL MISSING: {model_name} - {', '.join(missing)}")
    else:
        print(f"✓ {model_name}: All files present")

print("\n=== DIRECTORY STRUCTURE CHECK ===")
required_dirs = ["utils", "routes", "scripts", "data", "models"]
for dir_name in required_dirs:
    dir_path = backend_dir / dir_name
    if dir_path.exists():
        print(f"✓ {dir_name}/")
    else:
        issues.append(f"MISSING DIRECTORY: {dir_name}")
        print(f"✗ {dir_name}/ (NOT FOUND)")

if issues:
    print(f"\n=== SUMMARY: {len(issues)} Issues Found ===")
    for issue in issues:
        print(f" • {issue}")
    sys.exit(1)
else:
    print(f"\n✓ All syntax checks passed!")
    sys.exit(0)
