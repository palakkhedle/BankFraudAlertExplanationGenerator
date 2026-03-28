# 🔧 Technical Documentation

## Banking Fraud Alert Explanation Generator - Deep Dive

**FastAPI + Streamlit + Google Gemini Pro Architecture**

---

## Table of Contents

1. [System Architecture](#system-architecture)
2. [Backend Architecture](#backend-architecture)
3. [Frontend Architecture](#frontend-architecture)
4. [LLM Integration](#llm-integration)
5. [Guardrails Implementation](#guardrails-implementation)
6. [Prompt Engineering](#prompt-engineering)
7. [Data Models](#data-models)
8. [API Reference](#api-reference)
9. [Deployment](#deployment)
10. [Performance Optimization](#performance-optimization)

---

## System Architecture

### Component Overview

```
┌─────────────────────────────────────────────────────────┐
│                  Streamlit Frontend                      │
│  ┌───────────────────────────────────────────────────┐  │
│  │  streamlit_app.py                                 │  │
│  │  - User Interface                                 │  │
│  │  - Alert Input Forms                              │  │
│  │  - Multi-audience Tabs                            │  │
│  │  - Quality Metrics Display                        │  │
│  └───────────────────────────────────────────────────┘  │
│  ┌───────────────────────────────────────────────────┐  │
│  │  utils/api_client.py                              │  │
│  │  - HTTP Client                                    │  │
│  │  - Request/Response Handling                      │  │
│  └───────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────┘
                         ↓ HTTP REST API
┌─────────────────────────────────────────────────────────┐
│                  FastAPI Backend                         │
│  ┌───────────────────────────────────────────────────┐  │
│  │  app/main.py                                      │  │
│  │  - FastAPI Application                            │  │
│  │  - CORS Middleware                                │  │
│  │  - Logging Configuration                          │  │
│  └───────────────────────────────────────────────────┘  │
│  ┌───────────────────────────────────────────────────┐  │
│  │  app/api/routes.py                                │  │
│  │  - API Endpoints                                  │  │
│  │  - Request Validation                             │  │
│  │  - Response Formatting                            │  │
│  └───────────────────────────────────────────────────┘  │
│  ┌───────────────────────────────────────────────────┐  │
│  │  app/services/llm_service.py                      │  │
│  │  - Google Gemini Client                          │  │
│  │  - Prompt Engineering                             │  │
│  │  - Response Processing                            │  │
│  └───────────────────────────────────────────────────┘  │
│  ┌───────────────────────────────────────────────────┐  │
│  │  app/services/guardrails.py                       │  │
│  │  - Input Validation                               │  │
│  │  - PII Detection                                  │  │
│  │  - Hallucination Detection                        │  │
│  │  - Tone Validation                                │  │
│  └───────────────────────────────────────────────────┘  │
│  ┌───────────────────────────────────────────────────┐  │
│  │  app/models/alert.py                              │  │
│  │  - Pydantic Models                                │  │
│  │  - Data Validation                                │  │
│  │  - Type Safety                                    │  │
│  └───────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────┘
                         ↓ Google Gemini API
┌─────────────────────────────────────────────────────────┐
│              Google Gemini Pro (FREE)                    │
└─────────────────────────────────────────────────────────┘
```

---

## Backend Architecture

### FastAPI Application Structure

#### main.py - Application Entry Point

```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Banking Fraud Alert Explanation Generator API",
    description="LLM-powered API with guardrails",
    version="1.0.0"
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(router, prefix="/api", tags=["Fraud Alert Explanations"])
```

#### Configuration Management

```python
# app/config.py
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    OPENAI_API_KEY: str
    OPENAI_MODEL: str = "gpt-4-turbo-preview"
    ENVIRONMENT: str = "development"
    LOG_LEVEL: str = "INFO"
    
    class Config:
        env_file = ".env"
        case_sensitive = True
```

### API Endpoints

#### POST /api/generate-explanation

**Purpose:** Generate fraud alert explanations for multiple audiences

**Request Flow:**
1. Receive request with alert data
2. Validate input using Pydantic models
3. Apply pre-processing guardrails
4. For each audience:
   - Build system prompt
   - Build user prompt
   - Call OpenAI API
   - Apply post-processing guardrails
   - Analyze sentiment
5. Return all explanations with metadata

**Implementation:**
```python
@router.post("/generate-explanation", response_model=GenerateExplanationResponse)
async def generate_explanation(request: GenerateExplanationRequest):
    # Validate input
    is_valid, errors = guardrails.validate_input(request.alert.dict())
    if not is_valid:
        raise HTTPException(status_code=400, detail=errors)
    
    # Generate for each audience
    explanations = {}
    for audience in request.audiences:
        result = await llm_service.generate_explanation(
            alert_data=request.alert.dict(),
            audience=audience.value,
            language=request.language,
            temperature=request.temperature,
            max_tokens=request.max_tokens
        )
        explanations[audience.value] = result
    
    return GenerateExplanationResponse(
        explanations=explanations,
        sentiment_analysis=sentiment_data,
        processing_time=elapsed_time
    )
```

---

## Frontend Architecture

### Streamlit Application Structure

#### streamlit_app.py - Main Application

**Key Components:**

1. **Header Section**
   - Application title and description
   - Feature badges
   - Visual branding

2. **Sidebar Configuration**
   - Backend health check
   - Language selection
   - LLM parameter controls
   - Audience selection

3. **Alert Input Section**
   - Sample alert selector
   - Custom JSON input
   - Alert preview

4. **Generation Trigger**
   - Generate button
   - Loading spinner
   - Error handling

5. **Results Display**
   - Multi-audience tabs
   - Explanation text
   - Quality metrics
   - Export controls

#### API Client

```python
# frontend/utils/api_client.py
class APIClient:
    def __init__(self, base_url: str = "http://localhost:8000"):
        self.base_url = base_url
        self.session = requests.Session()
    
    def generate_explanations(self, alert_data, audiences, ...):
        response = self.session.post(
            f"{self.base_url}/api/generate-explanation",
            json=payload,
            timeout=120
        )
        return response.json()
```

---

## LLM Integration

### Google Gemini Client Configuration

```python
import google.generativeai as genai

class LLMService:
    def __init__(self):
        genai.configure(api_key=settings.GEMINI_API_KEY)
        self.model = genai.GenerativeModel(settings.GEMINI_MODEL)
```

### Model Selection Strategy

| Use Case | Model | Temperature | Max Tokens | Rationale |
|----------|-------|-------------|------------|-----------|
| Customer | gemini-pro | 0.7 | 500 | Balance creativity & accuracy |
| Staff | gemini-pro | 0.6 | 500 | More deterministic |
| Technical | gemini-pro | 0.5 | 600 | Precise, detailed |
| Executive | gemini-pro | 0.7 | 400 | Concise, strategic |
| Sentiment | gemini-pro | 0.3 | 150 | Fast, FREE |
| Translation | gemini-pro | 0.3 | 600 | Accurate, FREE |

### API Call Structure

```python
generation_config = genai.types.GenerationConfig(
    temperature=temperature,
    max_output_tokens=max_tokens,
)

response = self.model.generate_content(
    full_prompt,
    generation_config=generation_config
)

raw_explanation = response.text
```

---

## Guardrails Implementation

### 1. Input Validation (Pydantic)

```python
class FraudAlert(BaseModel):
    alertId: str
    fraudIndicators: List[FraudIndicator]
    riskScore: int = Field(ge=0, le=100)
    
    @validator('fraudIndicators')
    def validate_indicators(cls, v):
        if not v or len(v) == 0:
            raise ValueError('At least one fraud indicator required')
        return v
```

**Benefits:**
- Type safety
- Automatic validation
- Clear error messages
- API documentation generation

### 2. PII Detection & Removal

```python
class GuardrailsEngine:
    PII_PATTERNS = [
        (r'\b\d{16}\b', '****'),                          # Credit cards
        (r'\b\d{3}-\d{2}-\d{4}\b', '****'),              # SSN
        (r'\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b', '****'),  # Email
        (r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b', '****'),      # Phone
    ]
    
    def remove_pii(self, text: str) -> str:
        sanitized = text
        for pattern, replacement in self.PII_PATTERNS:
            sanitized = re.sub(pattern, replacement, sanitized, flags=re.IGNORECASE)
        return sanitized
```

**Test Cases:**
- ✅ Card: 1234567890123456 → ****
- ✅ SSN: 123-45-6789 → ****
- ✅ Email: user@bank.com → ****
- ✅ Phone: (555) 123-4567 → ****

### 3. Hallucination Detection

```python
def detect_hallucination(self, explanation: str, alert_data: Dict) -> tuple:
    alert_str = json.dumps(alert_data).lower()
    words = explanation.split()
    suspicious_numbers = []
    
    for word in words:
        cleaned = re.sub(r'[,$%]', '', word)
        try:
            num = float(cleaned)
            if num > 100 and str(int(num)) not in alert_str:
                suspicious_numbers.append(num)
        except ValueError:
            continue
    
    if len(suspicious_numbers) > 2:
        return True, f"Potential hallucination: {suspicious_numbers}"
    
    return False, []
```

**Detection Strategy:**
- Extract numbers from explanation
- Cross-reference with input data
- Flag numbers > 100 not in source
- Threshold: > 2 unverified numbers

### 4. Tone Validation

```python
PROHIBITED_PHRASES = [
    "your account has been compromised",
    "you have been hacked",
    "immediate action required",
    "urgent security breach",
    "your money is at risk"
]

def validate_tone(self, text: str) -> tuple:
    validated = text
    warnings = []
    
    for phrase in self.PROHIBITED_PHRASES:
        pattern = re.compile(re.escape(phrase), re.IGNORECASE)
        if pattern.search(validated):
            warnings.append(f"Prohibited phrase: {phrase}")
            validated = pattern.sub('[content filtered]', validated)
    
    return validated, warnings
```

### 5. Length Validation

```python
def validate_length(self, explanation: str, audience: str) -> tuple:
    word_count = len(explanation.split())
    
    length_limits = {
        'customer': (50, 150),
        'staff': (100, 250),
        'technical': (150, 350),
        'executive': (75, 200)
    }
    
    min_words, max_words = length_limits.get(audience, (50, 300))
    
    if word_count < min_words:
        return False, f"Too short ({word_count} words, min {min_words})"
    elif word_count > max_words:
        return False, f"Too long ({word_count} words, max {max_words})"
    
    return True, ""
```

---

## Prompt Engineering

### System Prompt Structure

```python
def _build_system_prompt(self, audience: str) -> str:
    base_prompt = """You are an expert banking fraud analyst.

CRITICAL GUARDRAILS:
1. NEVER fabricate details not in input
2. NEVER include PII
3. NEVER use alarming language
4. ALWAYS maintain professional tone
5. ALWAYS provide factual information only
6. NEVER make promises
7. ALWAYS include disclaimers when uncertain
8. Use **** for sensitive data"""
    
    audience_prompts = {
        'customer': """
TARGET: Bank Customer (Non-technical)
TONE: Empathetic, reassuring, simple
LANGUAGE: Plain English, no jargon
STRUCTURE:
- What happened (simple terms)
- Why flagged (1-2 reasons max)
- What happens next
- How to resolve
LENGTH: 3-4 sentences maximum
""",
        # ... other audiences
    }
    
    return base_prompt + "\n\n" + audience_prompts[audience]
```

### User Prompt Construction

```python
def _build_user_prompt(self, alert_data: Dict, language: str) -> str:
    prompt = f"""Generate fraud alert explanation:

ALERT INFORMATION:
{json.dumps(alert_data, indent=2)}

REQUIREMENTS:
- Use ONLY provided information
- Do not invent details
- Mask sensitive info (****)
- Focus on fraud indicators
- Provide clear guidance

{f"LANGUAGE: Generate in {language}" if language != "English" else ""}

Generate now:"""
    
    return prompt
```

---

## Data Models

### Core Pydantic Models

#### FraudAlert

```python
class FraudAlert(BaseModel):
    alertId: str
    timestamp: Optional[str]
    accountId: str
    cardLast4: Optional[str]
    transactionAmount: Optional[float]
    currency: Optional[str] = "USD"
    merchant: Optional[str]
    merchantCategory: Optional[str]
    transactionLocation: Optional[Location]
    userLocation: Optional[Location]
    fraudIndicators: List[FraudIndicator]
    deviceFingerprint: Optional[DeviceFingerprint]
    riskScore: int = Field(ge=0, le=100)
    status: Optional[str]
    actionTaken: Optional[str]
```

#### GenerateExplanationRequest

```python
class GenerateExplanationRequest(BaseModel):
    alert: FraudAlert
    audiences: List[Audience] = [all audiences]
    language: Optional[str] = "English"
    temperature: float = Field(default=0.7, ge=0, le=1)
    max_tokens: int = Field(default=500, ge=100, le=1000)
```

#### GenerateExplanationResponse

```python
class GenerateExplanationResponse(BaseModel):
    explanations: Dict[str, ExplanationResponse]
    sentiment_analysis: Optional[Dict[str, SentimentAnalysis]]
    processing_time: float
```

---

## API Reference

### Complete Endpoint List

| Method | Endpoint | Purpose |
|--------|----------|---------|
| POST | `/api/generate-explanation` | Generate multi-audience explanations |
| POST | `/api/translate` | Translate explanation |
| POST | `/api/analyze-sentiment` | Analyze text quality |
| GET | `/api/sample-alerts` | Get sample alerts |
| GET | `/api/health` | Health check |
| GET | `/docs` | Interactive API docs |
| GET | `/redoc` | Alternative API docs |

---

## Deployment

### Docker Deployment

**docker-compose.yml:**
```yaml
services:
  backend:
    build: ./backend
    ports:
      - "8000:8000"
    environment:
      - OPENAI_API_KEY=${OPENAI_API_KEY}
    command: uvicorn app.main:app --host 0.0.0.0 --port 8000

  frontend:
    build: ./frontend
    ports:
      - "8501:8501"
    depends_on:
      - backend
    command: streamlit run streamlit_app.py
```

**Commands:**
```bash
# Build and start
docker-compose up --build

# Stop
docker-compose down

# View logs
docker-compose logs -f
```

### Production Considerations

1. **Environment Variables**
   - Use secrets management (AWS Secrets Manager, HashiCorp Vault)
   - Never commit `.env` files

2. **Security**
   - Enable HTTPS/TLS
   - Configure CORS properly
   - Add rate limiting
   - Implement authentication

3. **Monitoring**
   - Add logging (ELK stack)
   - Set up error tracking (Sentry)
   - Monitor API usage
   - Track response times

4. **Scaling**
   - Use load balancer
   - Horizontal scaling with Kubernetes
   - Cache responses (Redis)
   - Queue long-running tasks (Celery)

---

## Performance Optimization

### 1. Async Operations

```python
async def generate_explanation(...):
    # Non-blocking I/O
    response = await self.client.chat.completions.create(...)
```

### 2. Parallel Processing

```python
# Generate all audiences in parallel
tasks = [
    llm_service.generate_explanation(alert, audience)
    for audience in audiences
]
results = await asyncio.gather(*tasks)
```

### 3. Caching Strategy

```python
# Cache sample alerts
@st.cache_resource
def get_api_client():
    return APIClient()

# Cache responses (optional)
@lru_cache(maxsize=100)
def get_cached_explanation(alert_id, audience):
    ...
```

### 4. Token Optimization

```python
# Minimize prompt tokens
compact_alert = {
    "id": alert["alertId"],
    "risk": alert["riskScore"],
    "indicators": [i["type"] for i in alert["fraudIndicators"]]
}
```

---

## Testing

### Unit Tests

```python
def test_remove_pii():
    text = "Card 1234567890123456 was used"
    result = guardrails.remove_pii(text)
    assert result == "Card **** was used"

def test_validate_tone():
    text = "Your account has been compromised!"
    result, warnings = guardrails.validate_tone(text)
    assert len(warnings) > 0
    assert "[content filtered]" in result
```

### Integration Tests

```python
async def test_generate_explanation():
    result = await llm_service.generate_explanation(
        sample_alert,
        "customer"
    )
    assert result["explanation"]
    assert result["metadata"]["audience"] == "customer"
```

---

## Troubleshooting

### Common Issues

| Issue | Cause | Solution |
|-------|-------|----------|
| Backend offline | Not running | `uvicorn app.main:app --reload` |
| Invalid API key | Wrong key in .env | Check OpenAI dashboard |
| Rate limit | Too many requests | Wait or upgrade plan |
| Slow generation | Large max_tokens | Reduce to 300-400 |
| CORS error | Frontend/backend mismatch | Check CORS config |

---

**Last Updated:** March 2024  
**Version:** 1.0.0  
**Tech Stack:** Python 3.11 + FastAPI + Streamlit + Google Gemini Pro (FREE)
