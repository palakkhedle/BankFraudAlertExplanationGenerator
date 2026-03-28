import requests
from typing import Dict, Any, List
import logging

logger = logging.getLogger(__name__)

class APIClient:
    """Client for communicating with FastAPI backend."""
    
    def __init__(self, base_url: str = "http://localhost:8000"):
        self.base_url = base_url
        self.session = requests.Session()
    
    def generate_explanations(
        self,
        alert_data: Dict[str, Any],
        audiences: List[str] = ["customer", "staff", "technical", "executive"],
        language: str = "English",
        temperature: float = 0.7,
        max_tokens: int = 500
    ) -> Dict[str, Any]:
        """
        Generate fraud alert explanations for multiple audiences.
        
        Args:
            alert_data: Fraud alert data dictionary
            audiences: List of target audiences
            language: Target language
            temperature: LLM temperature
            max_tokens: Maximum tokens per explanation
            
        Returns:
            API response with explanations and sentiment analysis
        """
        try:
            payload = {
                "alert": alert_data,
                "audiences": audiences,
                "language": language,
                "temperature": temperature,
                "max_tokens": max_tokens
            }
            
            response = self.session.post(
                f"{self.base_url}/api/generate-explanation",
                json=payload,
                timeout=120
            )
            response.raise_for_status()
            return response.json()
            
        except requests.exceptions.RequestException as e:
            logger.error(f"API request failed: {str(e)}")
            raise Exception(f"Failed to generate explanations: {str(e)}")
    
    def get_sample_alerts(self) -> List[Dict[str, Any]]:
        """
        Get list of sample fraud alerts.
        
        Returns:
            List of sample alerts
        """
        try:
            response = self.session.get(
                f"{self.base_url}/api/sample-alerts",
                timeout=10
            )
            response.raise_for_status()
            return response.json()["alerts"]
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Failed to fetch sample alerts: {str(e)}")
            raise Exception(f"Failed to fetch sample alerts: {str(e)}")
    
    def translate_explanation(self, text: str, target_language: str) -> str:
        """
        Translate explanation to target language.
        
        Args:
            text: Text to translate
            target_language: Target language
            
        Returns:
            Translated text
        """
        try:
            response = self.session.post(
                f"{self.base_url}/api/translate",
                params={"text": text, "target_language": target_language},
                timeout=30
            )
            response.raise_for_status()
            return response.json()["translated"]
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Translation failed: {str(e)}")
            raise Exception(f"Translation failed: {str(e)}")
    
    def health_check(self) -> bool:
        """
        Check if backend API is healthy.
        
        Returns:
            True if healthy, False otherwise
        """
        try:
            response = self.session.get(
                f"{self.base_url}/api/health",
                timeout=5
            )
            return response.status_code == 200
        except:
            return False
