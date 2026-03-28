from pydantic import BaseModel, Field, validator
from typing import List, Optional, Dict, Any
from datetime import datetime
from enum import Enum

class FraudIndicatorType(str, Enum):
    UNUSUAL_LOCATION = "unusual_location"
    HIGH_VALUE = "high_value"
    VELOCITY_CHECK = "velocity_check"
    CNP_FRAUD = "cnp_fraud"
    ACCOUNT_TAKEOVER = "account_takeover"
    SUSPICIOUS_MERCHANT = "suspicious_merchant"
    DEVICE_ANOMALY = "device_anomaly"
    CREDENTIAL_STUFFING = "credential_stuffing"
    SUSPICIOUS_IP = "suspicious_ip"
    CARD_TESTING = "card_testing"

class Severity(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

class FraudIndicator(BaseModel):
    type: str
    description: str
    riskScore: int = Field(ge=0, le=100)
    details: Optional[Dict[str, Any]] = None

class Location(BaseModel):
    city: Optional[str] = None
    state: Optional[str] = None
    country: Optional[str] = None
    coordinates: Optional[Dict[str, float]] = None

class DeviceFingerprint(BaseModel):
    deviceType: Optional[str] = None
    os: Optional[str] = None
    browser: Optional[str] = None
    isNewDevice: Optional[bool] = None
    vpnDetected: Optional[bool] = None

class FraudAlert(BaseModel):
    alertId: str
    timestamp: Optional[str] = None
    accountId: str
    cardLast4: Optional[str] = None
    transactionAmount: Optional[float] = None
    currency: Optional[str] = "USD"
    merchant: Optional[str] = None
    merchantCategory: Optional[str] = None
    transactionLocation: Optional[Location] = None
    userLocation: Optional[Location] = None
    fraudIndicators: List[FraudIndicator]
    deviceFingerprint: Optional[DeviceFingerprint] = None
    riskScore: int = Field(ge=0, le=100)
    status: Optional[str] = None
    actionTaken: Optional[str] = None
    
    @validator('fraudIndicators')
    def validate_indicators(cls, v):
        if not v or len(v) == 0:
            raise ValueError('At least one fraud indicator is required')
        return v

class Audience(str, Enum):
    CUSTOMER = "customer"
    STAFF = "staff"
    TECHNICAL = "technical"
    EXECUTIVE = "executive"

class GenerateExplanationRequest(BaseModel):
    alert: FraudAlert
    audiences: List[Audience] = [Audience.CUSTOMER, Audience.STAFF, Audience.TECHNICAL, Audience.EXECUTIVE]
    language: Optional[str] = "English"
    temperature: float = Field(default=0.7, ge=0, le=1)
    max_tokens: int = Field(default=500, ge=100, le=1000)

class ExplanationMetadata(BaseModel):
    model: str
    tokens: int
    audience: str
    timestamp: str
    language: str

class ExplanationResponse(BaseModel):
    explanation: str
    metadata: ExplanationMetadata

class SentimentAnalysis(BaseModel):
    sentiment: str
    empathy_score: int = Field(ge=0, le=10)
    professionalism_score: int = Field(ge=0, le=10)
    clarity_score: int = Field(ge=0, le=10)

class GenerateExplanationResponse(BaseModel):
    explanations: Dict[str, ExplanationResponse]
    sentiment_analysis: Optional[Dict[str, SentimentAnalysis]] = None
    processing_time: float
