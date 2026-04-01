#!/usr/bin/env python
"""Generate mock models for testing without data"""
import pickle
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
import numpy as np

# Create models directory
models_dir = Path(__file__).parent / "models"
models_dir.mkdir(exist_ok=True)

# Create a simple mock model for testing
print("🔨 Building mock Kaggle model...")
vectorizer = TfidfVectorizer(max_features=5000, stop_words='english')
model = LogisticRegression(random_state=42)

# Dummy train on simple phrases
dummy_texts = [
    "breaking news government scandal",
    "scientists discover cure",
    "authorities announce new policy",
    "source says fake news",
    "according to reports today",
    "shocking truth revealed",
    "study finds evidence",
    "doctor hated by industry"
] * 100

dummy_labels = ["FAKE", "FAKE", "REAL", "FAKE", "REAL", "FAKE", "REAL", "FAKE"] * 100

# Fit vectorizer and model
X = vectorizer.fit_transform(dummy_texts)
y = dummy_labels
model.fit(X, y)

# Save Kaggle model
kaggle_dir = models_dir
with open(kaggle_dir / "fake_news_model.pkl", "wb") as f:
    pickle.dump(model, f)
print(f"✓ Saved Kaggle model: {kaggle_dir / 'fake_news_model.pkl'}")

with open(kaggle_dir / "tfidf_vectorizer.pkl", "wb") as f:
    pickle.dump(vectorizer, f)
print(f"✓ Saved Kaggle vectorizer: {kaggle_dir / 'tfidf_vectorizer.pkl'}")

# Save LIAR model (same pipeline for demo)
liar_dir = models_dir / "liar"
liar_dir.mkdir(exist_ok=True)
with open(liar_dir / "fake_news_model.pkl", "wb") as f:
    pickle.dump(model, f)
print(f"✓ Saved LIAR model: {liar_dir / 'fake_news_model.pkl'}")

with open(liar_dir / "tfidf_vectorizer.pkl", "wb") as f:
    pickle.dump(vectorizer, f)
print(f"✓ Saved LIAR vectorizer: {liar_dir / 'tfidf_vectorizer.pkl'}")

# Verify models load
print("\n✓ Verifying models...")
with open(kaggle_dir / "fake_news_model.pkl", "rb") as f:
    model_test = pickle.load(f)
with open(kaggle_dir / "tfidf_vectorizer.pkl", "rb") as f:
    vec_test = pickle.load(f)

test_text = "breaking news shocking truth revealed"
X_test = vec_test.transform([test_text])
pred = model_test.predict(X_test)
proba = model_test.predict_proba(X_test)
print(f"✓ Test prediction: {pred[0]} (confidence: {max(proba[0]):.2%})")
print("\n✓ All mock models ready for demo!")
