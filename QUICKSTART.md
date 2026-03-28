# 🚀 Quick Start Guide

## Banking Fraud Alert Explanation Generator

Get up and running in 5 minutes!

---

## Prerequisites

- ✅ Python 3.11 or higher
- ✅ OpenAI API key ([Get one here](https://platform.openai.com/api-keys))
- ✅ Terminal/Command Line access

---

## Step 1: Get Your OpenAI API Key

1. Go to https://platform.openai.com/api-keys
2. Sign in or create an account
3. Click "Create new secret key"
4. Copy the key (starts with `sk-`)
5. Keep it safe - you'll need it in Step 3

---

## Step 2: Clone/Navigate to Project

```bash
cd windsurf-project
```

---

## Step 3: Configure API Key

### Option A: Using .env file (Recommended)

```bash
# Copy example file
cp .env.example backend/.env

# Edit the file and add your API key
# backend/.env:
OPENAI_API_KEY=sk-your-actual-api-key-here
OPENAI_MODEL=gpt-4-turbo-preview
```

### Option B: Using environment variable

```bash
export OPENAI_API_KEY=sk-your-actual-api-key-here
```

---

## Step 4: Start the Application

### Option A: Using Startup Scripts (Easiest)

**Terminal 1 - Start Backend:**
```bash
chmod +x start_backend.sh
./start_backend.sh
```

**Terminal 2 - Start Frontend:**
```bash
chmod +x start_frontend.sh
./start_frontend.sh
```

### Option B: Manual Start

**Terminal 1 - Backend:**
```bash
cd backend
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

**Terminal 2 - Frontend:**
```bash
cd frontend
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
streamlit run streamlit_app.py
```

### Option C: Using Docker

```bash
# Set your API key
export OPENAI_API_KEY=sk-your-key-here

# Start both services
docker-compose up --build
```

---

## Step 5: Access the Application

1. **Frontend (Streamlit):** http://localhost:8501
2. **Backend API Docs:** http://localhost:8000/docs

You should see:
- ✅ "Backend Connected" in the sidebar
- 🎨 Beautiful gradient UI
- 📥 Alert input form

---

## Step 6: Generate Your First Explanation

1. **Select Input Mode:** Click "Sample Alerts"
2. **Choose Alert:** Select "Unusual Location Transaction (HIGH)"
3. **Click Generate:** Press the big "🚀 Generate AI Explanations" button
4. **Wait:** AI processing takes 10-30 seconds
5. **View Results:** See explanations in 4 audience tabs!

---

## Troubleshooting

### Backend shows "❌ Backend Offline"

**Problem:** Backend not running  
**Solution:**
```bash
cd backend
uvicorn app.main:app --reload --port 8000
```

### "Invalid API key" error

**Problem:** Wrong or missing API key  
**Solution:**
1. Check `backend/.env` file exists
2. Verify key starts with `sk-`
3. No extra spaces or quotes
4. Restart backend after changing

### "Module not found" error

**Problem:** Dependencies not installed  
**Solution:**
```bash
cd backend  # or frontend
pip install -r requirements.txt
```

### Port already in use

**Problem:** Port 8000 or 8501 occupied  
**Solution:**
```bash
# Find and kill process
lsof -ti:8000 | xargs kill -9  # Backend
lsof -ti:8501 | xargs kill -9  # Frontend

# Or use different ports
uvicorn app.main:app --port 8001
streamlit run streamlit_app.py --server.port 8502
```

### Slow generation

**Problem:** Large max_tokens or slow connection  
**Solution:**
- Reduce max_tokens to 300-400 in sidebar
- Check internet connection
- Try GPT-3.5-turbo (edit backend/app/config.py)

---

## Next Steps

### Explore Features

1. **Try Different Alerts**
   - Multiple Failed Attempts (CRITICAL)
   - Card Not Present Fraud (MEDIUM)
   - Account Takeover Pattern (CRITICAL)

2. **Change Language**
   - Select Spanish, French, Hindi, etc. in sidebar
   - Generate new explanations

3. **Adjust Parameters**
   - Temperature: 0.3 (conservative) to 1.0 (creative)
   - Max Tokens: 100-1000 words

4. **View Quality Metrics**
   - Expand "📊 Quality Metrics" in each tab
   - See empathy, professionalism, clarity scores

5. **Export Results**
   - Click "💾 Download" to save as text file
   - Use for documentation or customer communication

### Custom Alerts

Try your own fraud alert JSON:

```json
{
  "alertId": "FRD-TEST-001",
  "accountId": "****1234",
  "riskScore": 75,
  "fraudIndicators": [
    {
      "type": "unusual_location",
      "description": "Transaction from new country",
      "riskScore": 75
    }
  ],
  "transactionAmount": 1500.00,
  "merchant": "Online Store"
}
```

### API Integration

Use the REST API directly:

```bash
curl -X POST http://localhost:8000/api/generate-explanation \
  -H "Content-Type: application/json" \
  -d @your_alert.json
```

---

## Demo Script (For AI Friday)

**5-Minute Demo:**

1. **Introduction** (1 min)
   - Show problem: Technical alerts → Clear explanations
   - Mention: GPT-4 + Guardrails

2. **Live Demo** (2 min)
   - Select "Unusual Location Transaction"
   - Click generate
   - Show all 4 audiences side-by-side

3. **Highlight Features** (1 min)
   - Quality metrics
   - Language change to Spanish
   - Download functionality

4. **Guardrails** (1 min)
   - Mention PII masking
   - Tone validation
   - Hallucination detection

---

## Getting Help

### Check Logs

**Backend:**
- Terminal running uvicorn shows all API requests
- Look for errors in red

**Frontend:**
- Terminal running streamlit shows UI logs
- Streamlit shows errors in browser

### API Documentation

Visit http://localhost:8000/docs for:
- Interactive API testing
- Request/response schemas
- Try endpoints directly

### Common Questions

**Q: Can I use GPT-3.5 instead of GPT-4?**  
A: Yes! Edit `backend/app/config.py` and change `OPENAI_MODEL` to `gpt-3.5-turbo`

**Q: How much does it cost?**  
A: GPT-4: ~$0.03 per generation. GPT-3.5: ~$0.002 per generation

**Q: Can I deploy this to production?**  
A: Yes! See README.md deployment section. Use Docker + cloud platform (AWS, GCP, Azure)

**Q: Does it work offline?**  
A: No, requires internet for OpenAI API calls

**Q: Can I add custom fraud types?**  
A: Yes! Edit `backend/app/data/sample_alerts.py` and add your scenarios

---

## Success Checklist

- [ ] Backend running on port 8000
- [ ] Frontend running on port 8501
- [ ] "✅ Backend Connected" shows in sidebar
- [ ] Sample alert generates explanations
- [ ] All 4 audience tabs display content
- [ ] Quality metrics appear
- [ ] Download works

---

**🎉 Congratulations! You're ready to demo!**

For detailed documentation, see:
- `README.md` - Complete guide
- `TECHNICAL_DOCUMENTATION.md` - Architecture deep dive
- `http://localhost:8000/docs` - API reference

**Built for AI Friday Event | Powered by OpenAI GPT-4**
