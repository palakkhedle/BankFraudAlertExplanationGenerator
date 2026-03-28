# 🔑 Google Gemini API Setup Guide

## ✅ Changes Made

Your application has been updated to use **Google Gemini API** instead of OpenAI!

### What Changed:
- ✅ Backend now uses `google-generativeai` SDK
- ✅ Configuration updated for `GEMINI_API_KEY`
- ✅ Default model: `gemini-pro` (free tier available!)
- ✅ All LLM calls now use Gemini API

---

## 🚀 How to Configure

### Step 1: Get Your Free Gemini API Key

1. Go to: https://makersuite.google.com/app/apikey
2. Sign in with your Google account
3. Click **"Create API Key"**
4. Copy your API key (starts with `AIza...`)

### Step 2: Add API Key to .env File

The `.env` file is already created at `backend/.env`. Now edit it:

```bash
# Open the file
nano backend/.env

# Or use your IDE to edit backend/.env
```

### Step 3: Paste Your API Key

Replace the placeholder with your actual Gemini API key:

```bash
GEMINI_API_KEY=AIzaSyYourActualGeminiAPIKeyHere
GEMINI_MODEL=gemini-pro
ENVIRONMENT=development
LOG_LEVEL=INFO
```

**Important:** 
- ✅ No quotes needed around the key
- ✅ No spaces before or after the `=`
- ✅ Key should start with `AIza`

---

## 🎯 Available Gemini Models

| Model | Description | Best For | Cost |
|-------|-------------|----------|------|
| `gemini-pro` | Text generation | General use, explanations | **FREE** (60 requests/min) |
| `gemini-pro-vision` | Text + images | Future multimodal features | FREE |
| `gemini-1.5-pro` | Latest model | Better reasoning | FREE (2 requests/min) |

**Default:** `gemini-pro` (recommended for this app)

To change model, edit `backend/.env`:
```bash
GEMINI_MODEL=gemini-1.5-pro
```

---

## 📊 Gemini vs OpenAI Comparison

| Feature | Google Gemini | OpenAI GPT-4 |
|---------|---------------|--------------|
| **Cost** | FREE (with limits) | $0.03 per request |
| **Speed** | Fast | Fast |
| **Quality** | Excellent | Excellent |
| **Free Tier** | 60 requests/min | No free tier |
| **Rate Limits** | Generous | Strict |

---

## 🚀 Start the Application

### Terminal 1 - Backend:
```bash
cd backend
pip install -r requirements.txt  # Install Gemini SDK
uvicorn app.main:app --reload
```

You should see:
```
INFO: Starting Banking Fraud Alert Explanation Generator API
INFO: Environment: development
INFO: Gemini Model: gemini-pro
```

### Terminal 2 - Frontend:
```bash
cd frontend
streamlit run streamlit_app.py
```

### Access:
- Frontend: http://localhost:8501
- API Docs: http://localhost:8000/docs

---

## ✅ Verify It's Working

1. Open http://localhost:8501
2. Check sidebar shows "✅ Backend Connected"
3. Select "Unusual Location Transaction"
4. Click "🚀 Generate AI Explanations"
5. Wait 10-20 seconds
6. See explanations in all 4 tabs!

---

## 🔧 Troubleshooting

### Error: "Invalid API key"

**Problem:** Wrong API key format or not set  
**Solution:**
```bash
# Check your .env file
cat backend/.env

# Make sure it looks like:
GEMINI_API_KEY=AIzaSy...your-key...
```

### Error: "Module not found: google.generativeai"

**Problem:** Gemini SDK not installed  
**Solution:**
```bash
cd backend
pip install google-generativeai==0.3.2
```

### Error: "Rate limit exceeded"

**Problem:** Too many requests (free tier: 60/min)  
**Solution:** Wait 1 minute and try again

### Slow responses

**Problem:** Gemini processing time  
**Solution:** 
- Normal for first request (cold start)
- Subsequent requests are faster
- Try `gemini-pro` instead of `gemini-1.5-pro`

---

## 💡 Tips for Best Results

### 1. Adjust Temperature
In Streamlit sidebar, try:
- **0.3-0.5** for more consistent, factual responses
- **0.7-0.9** for more creative explanations

### 2. Optimize Max Tokens
- **300-400 tokens** for faster responses
- **500-600 tokens** for detailed explanations

### 3. Use Appropriate Model
```bash
# For speed (recommended)
GEMINI_MODEL=gemini-pro

# For better quality (slower)
GEMINI_MODEL=gemini-1.5-pro
```

---

## 📝 What to Put in backend/.env

**Complete example:**

```bash
# Google Gemini API Configuration
GEMINI_API_KEY=AIzaSyDXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
GEMINI_MODEL=gemini-pro

# Application Settings
ENVIRONMENT=development
LOG_LEVEL=INFO
```

**That's it!** Just replace the `GEMINI_API_KEY` value with your actual key.

---

## 🎉 Benefits of Using Gemini

1. **Free Tier** - No credit card required
2. **Fast** - Quick response times
3. **Reliable** - Google infrastructure
4. **Generous Limits** - 60 requests/min free
5. **High Quality** - Excellent explanations
6. **Easy Setup** - Just one API key needed

---

## 🔄 Switch Back to OpenAI (Optional)

If you want to switch back to OpenAI:

```bash
# Restore backup
mv backend/app/services/llm_service_openai_backup.py backend/app/services/llm_service.py

# Update config
# Edit backend/app/config.py and change GEMINI_API_KEY back to OPENAI_API_KEY

# Update requirements.txt
# Replace google-generativeai with openai==1.12.0

# Update .env
OPENAI_API_KEY=sk-your-openai-key
OPENAI_MODEL=gpt-4-turbo-preview
```

---

## 📞 Need Help?

### Check Logs
```bash
# Backend logs (Terminal 1)
# Look for errors in red

# Frontend logs (Terminal 2)
# Streamlit shows errors in browser
```

### Test API Directly
```bash
# Health check
curl http://localhost:8000/api/health

# Should return:
{"status":"healthy","service":"fraud-alert-explainer-api","version":"1.0.0"}
```

### Verify API Key
Go to: https://makersuite.google.com/app/apikey
- Check if key is active
- Check rate limits
- Regenerate if needed

---

## 🎯 Quick Start Checklist

- [ ] Get Gemini API key from https://makersuite.google.com/app/apikey
- [ ] Edit `backend/.env` file
- [ ] Add: `GEMINI_API_KEY=AIza...your-key`
- [ ] Install dependencies: `pip install -r backend/requirements.txt`
- [ ] Start backend: `uvicorn app.main:app --reload`
- [ ] Start frontend: `streamlit run frontend/streamlit_app.py`
- [ ] Open http://localhost:8501
- [ ] Generate first explanation!

---

**🎉 You're all set! Enjoy your FREE AI-powered fraud alert generator!**

**Built for AI Friday Event | Now Powered by Google Gemini Pro (FREE!)**
