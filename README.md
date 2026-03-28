# 🛡️ AI-Powered Banking Fraud Alert Explanation Generator

**FastAPI + Streamlit + Google Gemini Pro**

An intelligent LLM-powered application that transforms technical banking fraud alerts into clear, actionable explanations tailored for different audiences. Built with Python FastAPI backend and Streamlit frontend.

![Python](https://img.shields.io/badge/Python-3.11-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109-green.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.31-red.svg)
![Gemini](https://img.shields.io/badge/Google-Gemini--Pro-blue.svg)

---

## 🎯 Problem Statement

Banking fraud detection systems generate technical alerts that are difficult for non-technical users to understand. This creates communication gaps between:
- **Customers** who need simple, reassuring explanations
- **Frontline staff** who need actionable guidance
- **Technical teams** who need detailed analysis
- **Executives** who need business impact assessment

**Solution:** LLM-powered explanation generator with intelligent guardrails that creates audience-specific explanations in real-time.

---

## ✨ Key Features

### **LLM Integration**
- Direct Google Gemini Pro API calls (FREE tier!)
- Structured prompts with audience-specific instructions
- Real-time generation with generous rate limits

### 🤖 LLM-Powered Generation
- **Google Gemini Pro Integration** - Advanced language model (FREE tier available!)
- **Multi-Audience Support** - Customer, Staff, Technical, Executive views
- **Real-time Generation** - Instant explanations via FastAPI
- **Context-Aware** - Analyzes fraud patterns and risk indicators

### 🛡️ Intelligent Guardrails
- **Pre-processing Validation** - Pydantic models for input sanitization
- **PII Detection & Removal** - Automatic masking of sensitive data
- **Hallucination Detection** - Cross-reference with source data
- **Tone Validation** - Prevents panic-inducing language
- **Prohibited Phrase Filtering** - Banking-appropriate communication
- **Length Validation** - Audience-specific word count limits

### 🌍 Advanced Features
- **Multi-Language Support** - 10+ languages with cultural adaptation
- **Sentiment Analysis** - Quality scoring (empathy, professionalism, clarity)
- **Export Options** - Download explanations as text files
- **Batch Processing Ready** - Extensible for multiple alerts
- **RESTful API** - Easy integration with existing systems

### 📊 Sample Fraud Scenarios
- Unusual geographic location transactions
- Multiple failed login attempts
- Card-not-present fraud patterns
- Account takeover indicators
- Suspicious merchant activity

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────┐
│      Streamlit Frontend (Port 8501)                  │
│  - Alert Input Form                                  │
│  - Multi-audience Tabs                               │
│  - Quality Metrics Dashboard                         │
│  - Export Controls                                   │
└─────────────────────────────────────────────────────┘
                      ↓ HTTP/REST
┌─────────────────────────────────────────────────────┐
│      FastAPI Backend (Port 8000)                     │
│  ┌───────────────────────────────────────────────┐  │
│  │  API Endpoints                                │  │
│  │  - POST /api/generate-explanation             │  │
│  │  - POST /api/analyze-sentiment                │  │
│  │  - POST /api/translate                        │  │
│  │  - GET  /api/sample-alerts                    │  │
│  └───────────────────────────────────────────────┘  │
│  ┌───────────────────────────────────────────────┐  │
│  │  LLM Service Layer                            │  │
│  │  - OpenAI Integration                         │  │
│  │  - Prompt Engineering                         │  │
│  │  - Response Processing                        │  │
│  └───────────────────────────────────────────────┘  │
│  ┌───────────────────────────────────────────────┐  │
│  │  Guardrails Engine                            │  │
│  │  - Input Validation (Pydantic)                │  │
│  │  - PII Detection & Masking                    │  │
│  │  - Hallucination Detection                    │  │
│  │  - Tone Validation                            │  │
│  └───────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────┘
                      ↓
┌─────────────────────────────────────────────────────┐
│           Google Gemini Pro API (FREE)               │
└─────────────────────────────────────────────────────┘
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- Google Gemini API key ([Get FREE key here](https://makersuite.google.com/app/apikey))
- pip or conda

### Installation

**1. Clone and navigate to project**
```bash
cd windsurf-project
```

**2. Set up environment variables**
```bash
cp .env.example backend/.env
# Edit backend/.env and add your FREE Gemini API key
```

**3. Install backend dependencies**
```bash
cd backend
pip install -r requirements.txt
```

**4. Install frontend dependencies**
```bash
cd ../frontend
pip install -r requirements.txt
```

### Running the Application

**Option 1: Run Separately (Development)**

Terminal 1 - Start Backend:
```bash
cd backend
uvicorn app.main:app --reload --port 8000
```

Terminal 2 - Start Frontend:
```bash
cd frontend
streamlit run streamlit_app.py
```

**Option 2: Run with Docker Compose (Production)**

```bash
# Set environment variable
export GEMINI_API_KEY=AIza-your-key-here

# Start both services
docker-compose up --build
```

### Access the Application

- **Frontend (Streamlit):** http://localhost:8501
- **Backend API Docs:** http://localhost:8000/docs
- **Backend ReDoc:** http://localhost:8000/redoc

---

## 📖 Usage Guide

### Using the Streamlit Interface

1. **Start the Application**
   - Backend should be running on port 8000
   - Frontend will show "✅ Backend Connected" in sidebar

2. **Select Input Mode**
   - **Sample Alerts:** Choose from 5 pre-configured fraud scenarios
   - **Custom JSON:** Paste your own fraud alert data

3. **Configure Settings** (Sidebar)
   - Select output language (10+ options)
   - Adjust LLM temperature (creativity level)
   - Set max tokens (explanation length)
   - Choose target audiences

4. **Generate Explanations**
   - Click "🚀 Generate AI Explanations"
   - Wait for AI processing (typically 10-30 seconds)
   - View results in audience-specific tabs

5. **Review Quality Metrics**
   - Expand "📊 Quality Metrics" in each tab
   - View empathy, professionalism, and clarity scores
   - Check sentiment analysis

6. **Export Results**
   - Click "💾 Download" to save as text file
   - Use "📋 Copy" to view formatted text

### Alert JSON Format

```json
{
  "alertId": "FRD-2024-001234",
  "timestamp": "2024-03-27T18:30:00Z",
  "accountId": "****5678",
  "riskScore": 82,
  "fraudIndicators": [
    {
      "type": "unusual_location",
      "description": "Transaction 1,400km from registered address",
      "riskScore": 75
    },
    {
      "type": "high_value",
      "description": "Amount 3.2x higher than average",
      "riskScore": 60
    }
  ],
  "transactionAmount": 2500.00,
  "merchant": "Electronics Store",
  "status": "pending_review"
}
```

---

## 🔧 API Reference

### Generate Explanations

**Endpoint:** `POST /api/generate-explanation`

**Request Body:**
```json
{
  "alert": { /* Alert object */ },
  "audiences": ["customer", "staff", "technical", "executive"],
  "language": "English",
  "temperature": 0.7,
  "max_tokens": 500
}
```

**Response:**
```json
{
  "explanations": {
    "customer": {
      "explanation": "Generated text...",
      "metadata": {
        "model": "gpt-4-turbo-preview",
        "tokens": 342,
        "audience": "customer",
        "timestamp": "2024-03-27T...",
        "language": "English"
      }
    }
  },
  "sentiment_analysis": {
    "customer": {
      "sentiment": "positive",
      "empathy_score": 8,
      "professionalism_score": 9,
      "clarity_score": 7
    }
  },
  "processing_time": 12.45
}
```

### Other Endpoints

- `GET /api/sample-alerts` - Get sample fraud alerts
- `POST /api/translate` - Translate explanation
- `POST /api/analyze-sentiment` - Analyze text quality
- `GET /api/health` - Health check

Full API documentation: http://localhost:8000/docs

---

## 📊 Sample Outputs

### Customer Explanation
> "We noticed a transaction for $2,500 at Electronics Mega Store in Mumbai, which is 1,400km from your usual location in Delhi. For your security, we've temporarily held this transaction. Please verify if this was you by calling us at 1-800-XXX-XXXX."

### Staff Explanation
> "Geographic anomaly detected: Transaction location (Mumbai) is 1,400km from customer's registered address (Delhi). Amount ($2,500) is 3.2x higher than average transaction ($780). Risk score: HIGH (82/100). Recommend immediate customer verification via phone. If confirmed fraudulent, initiate card block and dispute process."

### Technical Explanation
> "Alert FRD-2024-001234 | Risk Score: 82/100 | Indicators: (1) GEO_VELOCITY_CHECK - Distance: 1,400km, Threshold exceeded: 500km, Score: 75/100 (2) HIGH_VALUE_TRANSACTION - Amount: $2,500, Average: $780, Multiplier: 3.2x, Score: 60/100 | Device: New Android device, Chrome browser | Status: PENDING_REVIEW | Recommended action: Manual review + customer contact"

### Executive Explanation
> "High-risk transaction flagged: $2,500 purchase 1,400km from customer's location. Pattern consistent with card-not-present fraud. Estimated exposure: $2,500. Recommended strategy: Immediate customer verification to prevent potential loss and maintain customer trust."

---

## 🛡️ Guardrails Implementation

### 1. Input Validation (Pydantic)
```python
class FraudAlert(BaseModel):
    alertId: str
    fraudIndicators: List[FraudIndicator]
    riskScore: int = Field(ge=0, le=100)
    # ... validates all fields with type checking
```

### 2. PII Protection
- Automatically removes credit card numbers (16 digits)
- Masks Social Security Numbers
- Filters email addresses and phone numbers
- Replaces with `****`

### 3. Hallucination Detection
- Cross-references generated numbers with input data
- Flags suspicious content
- Validates factual accuracy

### 4. Tone Validation
```python
PROHIBITED_PHRASES = [
    "your account has been compromised",
    "you have been hacked",
    "immediate action required",
    # ... filters panic-inducing language
]
```

### 5. Length Validation
- Customer: 50-150 words
- Staff: 100-250 words
- Technical: 150-350 words
- Executive: 75-200 words

---

## 🔐 Security & Privacy

- ✅ **API Key Security** - Stored in backend environment variables
- ✅ **No Data Storage** - Explanations not persisted
- ✅ **PII Masking** - Automatic removal of sensitive data
- ✅ **HTTPS Ready** - Production deployment with SSL
- ✅ **CORS Configured** - Secure cross-origin requests
- ✅ **Input Validation** - Pydantic models prevent injection

---

## 📁 Project Structure

```
windsurf-project/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py                 # FastAPI application
│   │   ├── config.py               # Settings management
│   │   ├── models/
│   │   │   ├── alert.py            # Pydantic models
│   │   ├── services/
│   │   │   ├── llm_service.py      # OpenAI integration
│   │   │   ├── guardrails.py       # Safety checks
│   │   ├── api/
│   │   │   ├── routes.py           # API endpoints
│   │   └── data/
│   │       └── sample_alerts.py    # Sample data
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .env.example
│
├── frontend/
│   ├── streamlit_app.py            # Main Streamlit app
│   ├── utils/
│   │   └── api_client.py           # Backend API client
│   ├── requirements.txt
│   └── Dockerfile
│
├── docker-compose.yml
├── .env.example
├── README.md
└── TECHNICAL_DOCUMENTATION.md
```

---

## 🧪 Testing

### Test Backend API

```bash
# Health check
curl http://localhost:8000/api/health

# Get sample alerts
curl http://localhost:8000/api/sample-alerts

# Generate explanation (use sample alert JSON)
curl -X POST http://localhost:8000/api/generate-explanation \
  -H "Content-Type: application/json" \
  -d @sample_alert.json
```

### Test Frontend

1. Navigate to http://localhost:8501
2. Select "Sample Alerts" → "Unusual Location Transaction"
3. Click "Generate AI Explanations"
4. Verify all 4 audience tabs display content
5. Check quality metrics appear
6. Test download functionality

---

## 🚧 Future Enhancements

- [ ] Batch processing for multiple alerts
- [ ] PDF report generation with branding
- [ ] Email/Slack integration
- [ ] Custom prompt templates
- [ ] A/B testing for explanation quality
- [ ] Analytics dashboard
- [ ] Fine-tuned models for banking domain
- [ ] Real-time streaming responses
- [ ] Webhook support for alert systems
- [ ] Multi-tenant support
- [ ] RAG integration for historical context
- [ ] Vector database for similar alert retrieval

---

## 🤝 Contributing

This is a demo project for AI Friday Event. For production use:
1. Add comprehensive error handling
2. Implement rate limiting
3. Add authentication/authorization
4. Set up proper logging and monitoring
5. Add unit and integration tests
6. Implement caching strategy
7. Add database for alert history

---

## 📄 License

MIT License - See LICENSE file for details

---

## 👥 Authors

Built for **AI Friday Event** - Banking Fraud Alert Explanation Generator

---

## 🙏 Acknowledgments

- Google for Gemini Pro API and generous free tier
- FastAPI team for the excellent framework
- Streamlit team for rapid prototyping tools
- Python community for amazing libraries

---

## 📞 Support

### Common Issues

**Issue:** Backend shows "❌ Backend Offline"
- **Solution:** Ensure backend is running on port 8000
- Run: `cd backend && uvicorn app.main:app --reload`

**Issue:** "Invalid API key"
- **Solution:** Check `backend/.env` file has correct Gemini API key
- Format: `GEMINI_API_KEY=AIza...`
- Get FREE key: https://makersuite.google.com/app/apikey

**Issue:** "Rate limit exceeded"
- **Solution:** Wait a few seconds (Gemini free tier: 60 requests/min)

**Issue:** Slow generation
- **Solution:** Reduce max_tokens or ensure stable internet connection

### Getting Help

1. Check backend logs: Terminal running uvicorn
2. Check frontend logs: Terminal running streamlit
3. View API docs: http://localhost:8000/docs
4. Check Gemini API console: https://makersuite.google.com/app/apikey

---

## 🎯 AI Friday Event Demo Script

1. **Introduction** (2 min)
   - Show problem statement
   - Explain architecture

2. **Live Demo** (5 min)
   - Start application
   - Select "Unusual Location Transaction"
   - Generate explanations
   - Show all 4 audiences side-by-side
   - Highlight quality metrics

3. **Guardrails Demo** (3 min)
   - Show PII masking in action
   - Demonstrate tone validation
   - Explain hallucination detection

4. **Advanced Features** (2 min)
   - Change language to Spanish
   - Show sentiment analysis
   - Export explanation

5. **Q&A** (3 min)

---

**Built with ❤️ for AI Friday Event | Powered by Google Gemini Pro (FREE!) | FastAPI + Streamlit**
