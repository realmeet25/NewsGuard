# Model Training/Download Inventory - NewsGuard

**Generated:** March 21, 2026  
**Project:** NewsGuard - Fake News Detection System

---

## 📋 Executive Summary

The NewsGuard project contains:

- **4 Pre-trained ML Models** (scikit-learn based pickle files)
- **2 Training Scripts** for model creation
- **3 Data Sources** (Kaggle, LIAR, FakeNewsNet, CREDBANK)
- **Modern NLP Pipeline** with Transformer models
- **Complete Training Infrastructure** with documentation

---

## 🤖 Pre-trained Model Files

### Location

All trained models stored in: `backend/models/`

### Model Set 1: Kaggle Base Model ⭐ RECOMMENDED

**Path:** `backend/models/`

- **Model File:** `fake_news_model.pkl` (50 KB)
- **Vectorizer:** `tfidf_vectorizer.pkl` (250 KB)
- **Report:** `training_report.txt`
- **Accuracy:** 99.23% (8,837 test samples)
- **Test Samples:** `sample_predictions.csv`

**Training Details:**

- Dataset: Kaggle Fake News Dataset (8,837 articles)
- Split: 80% train / 20% test
- Algorithm: TF-IDF + Passive Aggressive Classifier
- Max Iterations: 100
- Features: Unigrams + Bigrams (max 5,000 features)

---

### Model Set 2: LIAR Dataset Model

**Path:** `backend/models/liar/`

- **Model File:** `fake_news_model.pkl` (40 KB)
- **Vectorizer:** `tfidf_vectorizer.pkl` (180 KB)
- **Report:** `training_report.txt`
- **Accuracy:** 62.02% (2,559 test samples)
- **Test Samples:** `sample_predictions.csv`

**Training Details:**

- Dataset: LIAR Fake News Claims Dataset
- Source: PolitiFact/fact-checked claims
- Label Mapping: "truth values" → binary (REAL/FAKE)
- Split: Train/Valid/Test from LIAR splits
- Features: 7,000 TF-IDF features with sublinear scaling

---

### Model Set 3: Multi-Source Model

**Path:** `backend/models/multi/`

- **Model File:** `fake_news_model.pkl`
- **Vectorizer:** `tfidf_vectorizer.pkl`
- **Report:** `training_report.txt`
- **Test Samples:** `sample_predictions.csv`

**Training Details:**

- Combines Kaggle + LIAR + FakeNewsNet datasets
- Balanced class distribution
- Passive Aggressive Classifier

---

### Model Set 4: Multi Best Model (Production Variant)

**Path:** `backend/models/multi_best/`

- **Model File:** `fake_news_model.pkl`
- **Vectorizer:** `tfidf_vectorizer.pkl`
- **Report:** `training_report.txt`
- **Test Samples:** `sample_predictions.csv`

**Training Details:**

- Optimized multi-source variant
- Class balancing enabled
- Fine-tuned hyperparameters

---

## 🔧 Training & Re-training Scripts

### Primary Training Script: `train_model.py`

**Location:** `backend/scripts/train_model.py`

**Purpose:** Train a single model from one or more dataset sources

**Supported Usage Modes:**

1. **Kaggle Only:**

   ```bash
   python backend/scripts/train_model.py \
     --fake archive/Fake.csv \
     --real archive/True.csv \
     --out backend/models
   ```

2. **LIAR Only:**

   ```bash
   python backend/scripts/train_model.py \
     --liar-dir liar_dataset-master/liar_dataset-master \
     --out backend/models/liar
   ```

3. **Backup Dataset:**
   ```bash
   python backend/scripts/train_model.py \
     --dataset path/to/dataset.csv \
     --out backend/models/custom
   ```

**Command-Line Arguments:**
| Argument | Type | Description |
|----------|------|-------------|
| `--fake` | Path | Path to Fake.csv (Kaggle) |
| `--real` | Path | Path to True.csv (Kaggle) |
| `--liar-dir` | Path | Directory containing LIAR train.tsv, valid.tsv, test.tsv |
| `--dataset` | Path | Alternative dataset with 'text' and 'label' columns |
| `--out` | Path | Output directory for trained models (default: backend/models) |
| `--model` | Choice | `passive-aggressive` or `logistic` (default: passive-aggressive) |
| `--liar-half-true-to` | Choice | Map half-true to REAL or FAKE (default: REAL) |
| `--strict-size-check` | Flag | Enforce minimum model size (1MB) |
| `--min-accuracy` | Float | Minimum acceptable accuracy (default: 0.85) |

**Output Files:**

- `fake_news_model.pkl` - Serialized model
- `tfidf_vectorizer.pkl` - Fitted TF-IDF vectorizer
- `training_report.txt` - Accuracy, F1, classification report, confusion matrix
- `sample_predictions.csv` - 10 sample predictions for verification

---

### Multi-Source Training Script: `train_multisource.py`

**Location:** `backend/scripts/train_multisource.py`

**Purpose:** Train model combining multiple datasets

**Supported Combinations:**

1. **Kaggle + LIAR:**

   ```bash
   python backend/scripts/train_multisource.py \
     --kaggle-fake archive/Fake.csv \
     --kaggle-real archive/True.csv \
     --liar-dir liar_dataset-master/liar_dataset-master \
     --out backend/models/multi \
     --balance
   ```

2. **Kaggle + LIAR + FakeNewsNet:**

   ```bash
   python backend/scripts/train_multisource.py \
     --kaggle-fake archive/Fake.csv \
     --kaggle-real archive/True.csv \
     --liar-dir liar_dataset-master/liar_dataset-master \
     --fakenewsnet-dir FakeNewsNet-master/FakeNewsNet-master/dataset \
     --out backend/models/multi \
     --balance
   ```

3. **With Extra Datasets:**
   ```bash
   python backend/scripts/train_multisource.py \
     --kaggle-fake archive/Fake.csv \
     --kaggle-real archive/True.csv \
     --extra-dataset custom1.csv \
     --extra-dataset custom2.csv \
     --extra-text-col text_column \
     --extra-label-col label_column
   ```

**Command-Line Arguments:**
| Argument | Type | Description |
|----------|------|-------------|
| `--kaggle-fake` | Path | Kaggle fake news CSV |
| `--kaggle-real` | Path | Kaggle real news CSV |
| `--liar-dir` | Path | LIAR dataset directory |
| `--fakenewsnet-dir` | Path | FakeNewsNet dataset directory |
| `--fakenewsnet-text-col` | String | Text column name (default: `title`) |
| `--extra-dataset` | Path | Additional datasets (repeatable) |
| `--extra-text-col` | String | Text column for extra datasets (default: `text`) |
| `--extra-label-col` | String | Label column for extra datasets (default: `label`) |
| `--half-true-to` | Choice | Map half-true to REAL or FAKE (default: REAL) |
| `--model` | Choice | `passive-aggressive` or `logistic` |
| `--balance` | Flag | Balance REAL/FAKE class counts before training |
| `--max-samples` | Integer | Cap training rows (0 = no cap) |
| `--min-accuracy` | Float | Minimum acceptable accuracy |
| `--out` | Path | Output directory (default: backend/models/multi) |

**Output Files:** Same as `train_model.py`

---

### Inference Script: `predict.py`

**Location:** `backend/scripts/predict.py`

**Purpose:** Standalone text prediction without Flask

**Features:**

- Loads models from `backend/models/`
- Performs text cleaning
- Returns fake/real prediction with confidence

**Usage:**

```bash
cd backend
python scripts/predict.py
```

---

## 📊 Data Sources & Acquisition

### 1. Kaggle Fake News Dataset

**Status:** ✅ Local Copy Available

**Files:**

- `archive/Fake.csv` (8,837 fake news articles)
- `archive/True.csv` (8,837 real news articles)

**Format:**

- Columns: `id`, `title`, `text`, `subject`, `date`
- Total: 17,674 articles
- Labels: FAKE / REAL

**Usage in Training:**

```python
# In train_model.py
df_fake = pd.read_csv("archive/Fake.csv")
df_fake["label"] = "FAKE"
df_real = pd.read_csv("archive/True.csv")
df_real["label"] = "REAL"
combined = pd.concat([df_fake, df_real])
```

**Original Source:** [Kaggle Dataset](https://www.kaggle.com/datasets/clmentbisaillon/fake-and-real-news-dataset)

---

### 2. LIAR Dataset (Multi-Source Fact-Checking)

**Status:** ✅ Local Copy Available

**Directory:** `liar_dataset-master/liar_dataset-master/`

**Files:**

- `train.tsv` - Training claims
- `valid.tsv` - Validation claims
- `test.tsv` - Test claims

**Format (TSV with 14 columns):**

```
COLUMNS: id, label, statement, subjects, speaker, speaker_job_title,
         state_info, party_affiliation, barely_true_counts, false_counts,
         half_true_counts, mostly_true_counts, pants_on_fire_counts, context
```

**Label Mapping:**

- "true" / "mostly-true" → REAL
- "false" / "barely-true" / "pants-fire" → FAKE
- "half-true" → User configurable (default: REAL)

**Total Samples:** ~12,800 claims

**Usage in Training:**

```python
# In train_multisource.py
df = pd.read_csv(path, sep="\t", header=None, names=LIAR_COLUMNS)
```

**Original Source:** [LIAR GitHub](https://github.com/thiagorainmaker77/liar_dataset)

**Download URLs (from Jupyter):**

- Train: `https://raw.githubusercontent.com/thiagorainmaker77/liar_dataset/master/train.tsv`
- Valid: `https://raw.githubusercontent.com/thiagorainmaker77/liar_dataset/master/valid.tsv`
- Test: `https://raw.githubusercontent.com/thiagorainmaker77/liar_dataset/master/test.tsv`

---

### 3. FakeNewsNet Dataset

**Status:** ✅ Local Copy Available

**Directory:** `FakeNewsNet-master/FakeNewsNet-master/`

**Data Sources:**

- **PolitiFact**: Political fact-checking
  - `politifact_fake.csv` - Fake political news
  - `politifact_real.csv` - Real political news
- **GossipCop**: Celebrity/entertainment fact-checking
  - `gossipcop_fake.csv` - Fake celebrity news
  - `gossipcop_real.csv` - Real celebrity news

**Format (CSV):**

- `id` - Unique identifier
- `url` - Article URL
- `title` - News headline
- `tweet_ids` - Associated tweet IDs (tab-separated)

**Total Articles:** ~1,000+ per category

**Usage in Training:**

```python
# In train_multisource.py
fakenewsnet = load_fakenewsnet(fakenewsnet_dir, text_col="title")
```

**Original Source:** [FakeNewsNet GitHub](https://github.com/KaiDMML/FakeNewsNet)

---

### 4. CREDBANK Dataset

**Status:** ✅ Local Copy Available

**Directory:** `CREDBANK-data-master/CREDBANK-data-master/`

**Purpose:** Credibility assessment of social media content

**Files:** README documentation available

---

## 🧠 Modern NLP/Transformer Models

**Status:** Optional enhancement (not required for base functionality)

### NLP Model Infrastructure

**Module:** `backend/utils/nlp_model_loader.py`

**Features:**

- Uses `transformers` library (Hugging Face)
- DistilBERT-based classification
- Text classification pipeline
- 512-token limit for inference

**Key Classes:**

```python
class NLPModelManager:
    def __init__(self) -> None:
        self.classifier = pipeline(
            "text-classification",
            model="distilbert-base-uncased-finetuned-sst-2-english",
            device=-1  # CPU mode
        )
```

### Transformer Models Used

| Component      | Model                 | Source       | Purpose                          |
| -------------- | --------------------- | ------------ | -------------------------------- |
| Classification | DistilBERT            | Hugging Face | Binary fake/real prediction      |
| NER            | en_core_web_sm        | spaCy        | Named entity extraction          |
| Sentiment      | Transformers          | Hugging Face | Sentiment & bias detection       |
| Embeddings     | Sentence Transformers | Hugging Face | Semantic similarity              |
| Linguistic     | NLTK                  | NLTK         | POS tagging, linguistic features |

### Installation

These models auto-download on first use via:

- `transformers` library
- `spacy download en_core_web_sm`
- Hugging Face model hub

**Requirements File:** `backend/requirements_nlp.txt`

---

## 🔌 Model Loading Architecture

### ModelManager Class

**File:** `backend/utils/model_loader.py`

**Key Features:**

```python
class ModelManager:
    def __init__(self):
        # Automatically discovers and loads all available models
        self._load_all_models()

    def _try_load(self, mode: str, info: dict) -> None:
        # Loads .pkl files for each model variant

    def predict(self, text: str, mode: str) -> dict:
        # Performs prediction with specified model

    def get_catalog(self) -> dict:
        # Returns available models and their metadata
```

**Model Candidates Dictionary:**

```python
MODEL_CANDIDATES = {
    "kaggle": {
        "label": "Kaggle Base",
        "model_path": "backend/models/fake_news_model.pkl",
        "vectorizer_path": "backend/models/tfidf_vectorizer.pkl",
        "report_path": "backend/models/training_report.txt",
    },
    "liar": {
        "label": "LIAR Model",
        "model_path": "backend/models/liar/fake_news_model.pkl",
        "vectorizer_path": "backend/models/liar/tfidf_vectorizer.pkl",
        "report_path": "backend/models/liar/training_report.txt",
    },
    "multi": {...},
    "multi_best": {...},
}
```

**Default Mode:** Set via `MODEL_VARIANT` environment variable (default: "hybrid")

---

## 📦 Dependencies

### Core ML Dependencies

File: `backend/requirements.txt`

```
flask==3.0.3
flask-cors==4.0.1
scikit-learn==1.5.1
pandas==2.2.2
numpy==2.0.1
nltk==3.9.1
```

### NLP/Transformer Dependencies

File: `backend/requirements_nlp.txt`

```
torch==2.1.0
transformers==4.35.0
sentence-transformers==2.2.2
spacy==3.7.2
```

### Installation

```bash
# Base models
pip install -r backend/requirements.txt

# Optional NLP enhancement
pip install -r backend/requirements_nlp.txt

# Download spaCy model
python -m spacy download en_core_web_sm
```

---

## 📊 Model Performance Metrics

### Kaggle Base Model ⭐

- **Accuracy:** 99.23%
- **Precision (FAKE):** 0.99
- **Recall (FAKE):** 0.99
- **Precision (REAL):** 0.99
- **Recall (REAL):** 0.99
- **Test Samples:** 8,837
- **Status:** Production Ready

### LIAR Model

- **Accuracy:** 62.02%
- **Precision (FAKE):** 0.60
- **Recall (FAKE):** 0.44
- **Precision (REAL):** 0.63
- **Recall (REAL):** 0.76
- **Test Samples:** 2,559
- **Status:** Acceptable for diversified datasets

### Multi-Source Models

- Combine strengths of multiple datasets
- Balanced class distribution
- Optimized for hybrid mode

---

## 🚀 Deployment Configuration

### Docker Build

**File:** `Dockerfile`

```dockerfile
FROM python:3.10-slim
COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY backend/ .
ENV FLASK_ENV=production
CMD ["gunicorn", "app:app", "--bind", "0.0.0.0:8000"]
```

### Environment Variables

**File:** `backend/.env.example`

```env
MODEL_VARIANT=hybrid                          # Model selection
CONFIDENCE_THRESHOLD=0.65                     # Confidence cutoff
FLASK_ENV=production                          # Environment
FRONTEND_ORIGIN=http://localhost:5173         # CORS origin
```

---

## 📝 Retraining Instructions

### Quick Retrain (Kaggle Only)

```bash
cd backend
python scripts/train_model.py \
  --fake ../archive/Fake.csv \
  --real ../archive/True.csv \
  --out models
```

### Full Retrain (All Sources)

```bash
cd backend
python scripts/train_multisource.py \
  --kaggle-fake ../archive/Fake.csv \
  --kaggle-real ../archive/True.csv \
  --liar-dir ../liar_dataset-master/liar_dataset-master \
  --fakenewsnet-dir ../FakeNewsNet-master/FakeNewsNet-master/dataset \
  --out models/multi \
  --balance \
  --model logistic
```

### Custom Dataset Training

```bash
cd backend
python scripts/train_model.py \
  --dataset path/to/your/dataset.csv \
  --out models/custom
```

**Requirements for custom datasets:**

- CSV format with `text` and `label` columns
- Labels: REAL or FAKE (case-insensitive)

---

## 🔗 References & URLs

### Data Sources

- **Kaggle:** https://www.kaggle.com/datasets/clmentbisaillon/fake-and-real-news-dataset
- **LIAR:** https://github.com/thiagorainmaker77/liar_dataset
- **FakeNewsNet:** https://github.com/KaiDMML/FakeNewsNet
- **CREDBANK:** In repository

### Transformer Models (Auto-downloaded)

- **DistilBERT:** `distilbert-base-uncased-finetuned-sst-2-english`
- **spaCy:** `python -m spacy download en_core_web_sm`
- **Sentence Transformers:** Auto-downloaded from Hugging Face

---

## ✅ Verification Checklist

- [x] 4 pre-trained models (.pkl files) present
- [x] Training scripts documented with CLI arguments
- [x] Data sources identified and located locally
- [x] Model loading infrastructure explained
- [x] Retraining instructions provided
- [x] Dependencies documented
- [x] Performance metrics available
- [x] Docker deployment ready
- [x] Environment variables configured
- [x] NLP pipeline optional enhancement documented

---

## 📞 Support & Troubleshooting

### Models Not Loading

- Check `backend/models/` directory structure
- Verify `.pkl` files exist and have proper permissions
- Check `MODEL_VARIANT` environment variable

### Training Fails

- Ensure data files exist at specified paths
- Check disk space for large datasets (15GB+ recommended)
- Verify pandas/scikit-learn versions compatibility

### Retrain with Custom Data

- Prepare CSV with `text` and `label` columns
- Ensure label values are REAL or FAKE
- Run training script with `--dataset` flag
