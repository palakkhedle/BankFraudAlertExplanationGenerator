from fastapi import APIRouter, HTTPException, status
from typing import Dict, Any
import time
import logging
from app.models.alert import (
    GenerateExplanationRequest,
    GenerateExplanationResponse,
    ExplanationResponse,
    ExplanationMetadata,
    SentimentAnalysis,
    Audience
)
from app.services.llm_service import llm_service
from app.services.guardrails import guardrails
from app.data.sample_alerts import SAMPLE_ALERTS

logger = logging.getLogger(__name__)
router = APIRouter()

@router.post("/generate-explanation", response_model=GenerateExplanationResponse)
async def generate_explanation(request: GenerateExplanationRequest):
    """
    Generate fraud alert explanations for multiple audiences.
    
    This endpoint:
    1. Validates the input alert data
    2. Generates explanations for each requested audience
    3. Applies comprehensive guardrails
    4. Performs sentiment analysis on each explanation
    5. Returns all results with metadata
    """
    try:
        start_time = time.time()
        
        is_valid, errors = guardrails.validate_input(request.alert.dict())
        if not is_valid:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Invalid alert data: {', '.join(errors)}"
            )
        
        explanations = {}
        sentiment_analysis = {}
        
        alert_dict = request.alert.dict()
        
        for audience in request.audiences:
            try:
                result = await llm_service.generate_explanation(
                    alert_data=alert_dict,
                    audience=audience.value,
                    language=request.language,
                    temperature=request.temperature,
                    max_tokens=request.max_tokens
                )
                
                explanations[audience.value] = ExplanationResponse(
                    explanation=result['explanation'],
                    metadata=ExplanationMetadata(**result['metadata'])
                )
                
                sentiment = await llm_service.analyze_sentiment(result['explanation'])
                sentiment_analysis[audience.value] = SentimentAnalysis(**sentiment)
                
            except Exception as e:
                logger.error(f"Error generating explanation for {audience.value}: {str(e)}")
                raise HTTPException(
                    status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                    detail=f"Failed to generate explanation for {audience.value}: {str(e)}"
                )
        
        processing_time = time.time() - start_time
        
        return GenerateExplanationResponse(
            explanations=explanations,
            sentiment_analysis=sentiment_analysis,
            processing_time=processing_time
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Unexpected error in generate_explanation: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )

@router.post("/translate")
async def translate_explanation(
    text: str,
    target_language: str
):
    """
    Translate an explanation to a different language.
    """
    try:
        translated = await llm_service.translate_explanation(text, target_language)
        return {
            "original": text,
            "translated": translated,
            "target_language": target_language
        }
    except Exception as e:
        logger.error(f"Translation error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Translation failed: {str(e)}"
        )

@router.post("/analyze-sentiment")
async def analyze_sentiment(text: str):
    """
    Analyze sentiment and quality metrics of an explanation.
    """
    try:
        analysis = await llm_service.analyze_sentiment(text)
        return SentimentAnalysis(**analysis)
    except Exception as e:
        logger.error(f"Sentiment analysis error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Sentiment analysis failed: {str(e)}"
        )

@router.get("/sample-alerts")
async def get_sample_alerts():
    """
    Get list of sample fraud alerts for testing.
    """
    return {
        "count": len(SAMPLE_ALERTS),
        "alerts": SAMPLE_ALERTS
    }

@router.get("/health")
async def health_check():
    """
    Health check endpoint.
    """
    return {
        "status": "healthy",
        "service": "fraud-alert-explainer-api",
        "version": "1.0.0"
    }
