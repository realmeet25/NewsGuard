# NewsGuard Quick Setup for Demo

## 1. Add Groq API Key (REQUIRED for URL verification)

Edit `backend/.env`:

```bash
GROQ_API_KEY=gsk_xxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

Get a free key at: https://console.groq.com/keys

## 2. Install Dependencies

Backend:

```bash
cd backend
pip install -r requirements.txt
```

Frontend (optional for testing API with Postman):

```bash
cd frontend
npm install
```

## 3. Run the Demo

**Terminal 1 - Start Flask Backend**:

```bash
cd backend
python -m backend.app
# Runs on http://localhost:5000
```

**Terminal 2 - Start React Frontend** (optional):

```bash
cd frontend
npm run dev
# Runs on http://localhost:5173
```

**Test API**:

```bash
curl -X POST http://localhost:5000/api/analyze \
  -H "Content-Type: application/json" \
  -d '{"text":"This is a sample news article about technology. Scientists have discovered a breakthrough.", "mode":"hybrid"}'
```

## 4. Browser Testing (Full E2E)

1. Open http://localhost:5173
2. Paste a news article into the input field
3. Click "Analyze Now"
4. Verify:
   - ✓ Credibility score displays (0-100)
   - ✓ Meter fills based on score
   - ✓ Flagged keywords highlighted
   - ✓ Prediction (FAKE/REAL) shown
   - ✓ Confidence percentage visible
   - ✓ No console errors

## 5. Extended Features (Optional)

**Install NLP modules** for advanced analysis:

```bash
pip install -r requirements_nlp.txt
python -m spacy download en_core_web_sm
```

Then use `use_nlp=true` in API requests:

```bash
curl -X POST http://localhost:5000/api/analyze \
  -H "Content-Type: application/json" \
  -d '{"text":"...", "mode":"hybrid", "use_nlp":true}'
```

---

## Demo Article Examples

### Example 1: Obvious Fake News

```
Breaking: Government hiding shocking truth about aliens! Shocking documents reveal classified information.
Authorities refuse to comment. Could not be reached for comment. Scientists announce breakthrough discovery
that experts claim proves the government conspiracy. Doctors hate this miracle cure!
```

**Expected**: Low credibility score, multiple flagged keywords

### Example 2: Real News Article

```
According to a recent study published in the journal Nature, researchers have discovered new evidence
about climate change impacts on marine ecosystems. The study, conducted by scientists from multiple institutions,
analyzed data from over 500 locations across the world. Officials from the Environmental Protection Agency confirmed
these findings in a statement yesterday.
```

**Expected**: High credibility score, minimal red flags

---

## Troubleshooting

**Port 5000 already in use?**

```bash
netstat -ano | findstr :5000  # Find process
taskkill /PID <PID> /F        # Kill process
```

**CORS errors?**

- Check `.env` has correct `FRONTEND_ORIGIN`
- Restart Flask after .env changes

**Models not loading?**

- Verify `backend/models/fake_news_model.pkl` exists
- Verify `backend/models/liar/fake_news_model.pkl` exists

**NLP not available?**

- Install: `pip install spacy transformers sentence-transformers`
- Download: `python -m spacy download en_core_web_sm`

---

**All set! Ready for demo** ✅
