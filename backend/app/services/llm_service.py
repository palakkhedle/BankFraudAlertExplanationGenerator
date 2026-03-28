import google.generativeai as genai
from typing import Dict, Any, Optional
import json
import logging
from datetime import datetime
from app.config import settings
from app.services.guardrails import guardrails

logger = logging.getLogger(__name__)

class LLMService:
    """
    LLM service for generating fraud alert explanations using Google Gemini with guardrails.
    """
    
    def __init__(self):
        genai.configure(api_key=settings.GEMINI_API_KEY)
        # Use Gemini 1.5 Flash - higher free tier quota (1,500 req/day)
        self.model = genai.GenerativeModel('gemini-1.5-flash')
    
    def _build_system_prompt(self, audience: str) -> str:
        """Build audience-specific system prompt with guardrails."""
        
        base_prompt = """You are an expert banking fraud analyst who translates technical fraud alerts into clear, actionable explanations.

CRITICAL GUARDRAILS:
1. NEVER fabricate transaction details not present in the input
2. NEVER include actual account numbers, card numbers, or PII
3. NEVER use alarming or panic-inducing language
4. ALWAYS maintain professional, empathetic tone
5. ALWAYS provide factual information only
6. NEVER make promises about outcomes
7. ALWAYS include appropriate disclaimers when uncertain
8. Use masked information (****) for sensitive data"""
        
        audience_prompts = {
            'customer': """
TARGET AUDIENCE: Bank Customer (Non-technical)
TONE: Empathetic, reassuring, simple
LANGUAGE: Plain English, no jargon
STRUCTURE:
- Start with what happened (simple terms)
- Explain why it was flagged (1-2 reasons max)
- What happens next (clear steps)
- How to resolve (actionable)
LENGTH: 3-4 sentences maximum
AVOID: Technical terms, fear-mongering, complexity
EXAMPLE TONE: "We noticed something unusual with your recent transaction and wanted to make sure it's really you. This is a standard security measure to protect your account."
""",
            'staff': """
TARGET AUDIENCE: Bank Frontline Staff
TONE: Professional, actionable, clear
LANGUAGE: Banking terminology acceptable
STRUCTURE:
- Alert summary with key indicators
- Risk assessment and reasoning
- Recommended actions with priority
- Customer communication guidance
LENGTH: 5-6 sentences
INCLUDE: Specific next steps, escalation criteria
EXAMPLE TONE: "High-risk alert triggered by geographic anomaly. Recommend immediate customer verification via registered phone number. If confirmed fraudulent, initiate card block procedure."
""",
            'technical': """
TARGET AUDIENCE: Fraud Investigation Team
TONE: Analytical, detailed, precise
LANGUAGE: Technical fraud terminology
STRUCTURE:
- Alert classification and severity
- Detailed fraud indicators with scores
- Pattern analysis and correlations
- Investigation recommendations
LENGTH: 6-8 sentences
INCLUDE: Risk scores, rule IDs, technical details
EXAMPLE TONE: "Alert FRD-001234 | Risk Score: 82/100 | Primary indicators: GEO_VELOCITY_CHECK (75), HIGH_VALUE_TRANSACTION (60). Device fingerprint shows new Android device from Mumbai, 1400km from registered address."
""",
            'executive': """
TARGET AUDIENCE: Executive Leadership
TONE: Strategic, concise, business-focused
LANGUAGE: Business impact terminology
STRUCTURE:
- High-level summary
- Business impact assessment
- Risk exposure
- Recommended strategy
LENGTH: 4-5 sentences
FOCUS: Business implications, not technical details
EXAMPLE TONE: "High-risk transaction flagged: $2,500 exposure. Pattern consistent with card-not-present fraud. Immediate customer verification recommended to prevent loss and maintain customer trust."
"""
        }
        
        return base_prompt + "\n\n" + audience_prompts.get(audience, audience_prompts['customer'])
    
    def _build_user_prompt(self, alert_data: Dict[str, Any], language: str = "English") -> str:
        """Build user prompt with alert data."""
        
        prompt = f"""Generate a fraud alert explanation based on the following data:

ALERT INFORMATION:
{json.dumps(alert_data, indent=2)}

REQUIREMENTS:
- Use ONLY the information provided above
- Do not invent or assume additional details
- Mask any sensitive information (use **** for account numbers)
- Focus on the fraud indicators present in the data
- Provide clear, actionable guidance

"""
        if language != "English":
            prompt += f"LANGUAGE: Generate the explanation in {language}\n"
        
        prompt += "\nGenerate the explanation now:"
        
        return prompt
    
    async def generate_explanation(
        self,
        alert_data: Dict[str, Any],
        audience: str,
        language: str = "English",
        temperature: float = 0.7,
        max_tokens: int = 500
    ) -> Dict[str, Any]:
        """
        Generate fraud alert explanation for specific audience.
        
        Args:
            alert_data: Fraud alert data dictionary
            audience: Target audience (customer, staff, technical, executive)
            language: Target language for explanation
            temperature: LLM temperature (0-1)
            max_tokens: Maximum tokens in response
            
        Returns:
            Dictionary with explanation and metadata
        """
        try:
            system_prompt = self._build_system_prompt(audience)
            user_prompt = self._build_user_prompt(alert_data, language)
            
            full_prompt = f"{system_prompt}\n\n{user_prompt}"
            
            logger.info(f"Generating explanation for audience: {audience}")
            
            generation_config = genai.types.GenerationConfig(
                temperature=temperature,
                max_output_tokens=max_tokens,
            )
            
            response = self.model.generate_content(
                full_prompt,
                generation_config=generation_config
            )
            
            raw_explanation = response.text
            
            guardrail_result = guardrails.apply_all_guardrails(
                raw_explanation,
                alert_data,
                audience
            )
            
            if guardrail_result['warnings']:
                logger.warning(f"Guardrail warnings for {audience}: {guardrail_result['warnings']}")
            
            return {
                'explanation': guardrail_result['validated_text'],
                'metadata': {
                    'model': settings.GEMINI_MODEL,
                    'tokens': len(raw_explanation.split()),
                    'audience': audience,
                    'timestamp': datetime.utcnow().isoformat(),
                    'language': language,
                    'guardrail_warnings': guardrail_result['warnings'],
                    'passed_all_checks': guardrail_result['passed_all_checks']
                }
            }
            
        except Exception as e:
            logger.error(f"Error generating explanation for {audience}: {str(e)}")
            raise
    
    async def analyze_sentiment(self, text: str) -> Dict[str, Any]:
        """
        Analyze sentiment and quality metrics of explanation.
        
        Args:
            text: Explanation text to analyze
            
        Returns:
            Dictionary with sentiment scores
        """
        try:
            prompt = f"""Analyze the sentiment and tone of the following banking communication. 
Return ONLY a valid JSON object with these exact fields:
{{
  "sentiment": "positive" or "neutral" or "negative",
  "empathy_score": integer from 0-10,
  "professionalism_score": integer from 0-10,
  "clarity_score": integer from 0-10
}}

Text to analyze:
{text}"""
            
            generation_config = genai.types.GenerationConfig(
                temperature=0.3,
                max_output_tokens=150,
            )
            
            response = self.model.generate_content(
                prompt,
                generation_config=generation_config
            )
            
            analysis_text = response.text
            analysis_text = analysis_text.strip()
            if analysis_text.startswith('```json'):
                analysis_text = analysis_text[7:]
            if analysis_text.endswith('```'):
                analysis_text = analysis_text[:-3]
            analysis_text = analysis_text.strip()
            
            analysis = json.loads(analysis_text)
            
            return analysis
            
        except Exception as e:
            logger.error(f"Error analyzing sentiment: {str(e)}")
            return {
                "sentiment": "neutral",
                "empathy_score": 5,
                "professionalism_score": 5,
                "clarity_score": 5
            }
    
    async def translate_explanation(self, text: str, target_language: str) -> str:
        """
        Translate explanation to target language.
        
        Args:
            text: Text to translate
            target_language: Target language
            
        Returns:
            Translated text
        """
        try:
            prompt = f"""You are a professional translator specializing in banking and financial communications. 
Translate the following text to {target_language} while maintaining the professional tone and accuracy. 
Preserve any masked information (****).

Text to translate:
{text}"""
            
            generation_config = genai.types.GenerationConfig(
                temperature=0.3,
                max_output_tokens=600,
            )
            
            response = self.model.generate_content(
                prompt,
                generation_config=generation_config
            )
            
            return response.text
            
        except Exception as e:
            logger.error(f"Error translating to {target_language}: {str(e)}")
            raise

llm_service = LLMService()
