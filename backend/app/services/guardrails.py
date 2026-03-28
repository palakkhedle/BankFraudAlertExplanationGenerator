import re
import json
from typing import Dict, Any, List
import logging

logger = logging.getLogger(__name__)

class GuardrailsEngine:
    """
    Comprehensive guardrails system for fraud alert explanations.
    Implements multiple layers of safety checks.
    """
    
    PROHIBITED_PHRASES = [
        "your account has been compromised",
        "you have been hacked",
        "immediate action required",
        "urgent security breach",
        "your money is at risk",
        "account suspended",
        "verify immediately or lose access",
        "your card has been stolen",
        "unauthorized access detected"
    ]
    
    PII_PATTERNS = [
        (r'\b\d{16}\b', '****'),
        (r'\b\d{4}[-\s]?\d{4}[-\s]?\d{4}[-\s]?\d{4}\b', '****'),
        (r'\b\d{3}-\d{2}-\d{4}\b', '****'),
        (r'\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b', '****'),
        (r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b', '****'),
        (r'\(\d{3}\)\s*\d{3}[-.]?\d{4}', '****'),
    ]
    
    def __init__(self):
        self.validation_results = []
    
    def validate_input(self, alert_data: Dict[str, Any]) -> tuple[bool, List[str]]:
        """
        Validates input alert data before processing.
        
        Returns:
            tuple: (is_valid, list_of_errors)
        """
        errors = []
        
        if not alert_data.get('alertId'):
            errors.append("Missing required field: alertId")
        
        if not alert_data.get('fraudIndicators'):
            errors.append("Missing required field: fraudIndicators")
        elif not isinstance(alert_data['fraudIndicators'], list):
            errors.append("fraudIndicators must be a list")
        elif len(alert_data['fraudIndicators']) == 0:
            errors.append("At least one fraud indicator is required")
        
        risk_score = alert_data.get('riskScore')
        if risk_score is not None:
            if not isinstance(risk_score, (int, float)):
                errors.append("riskScore must be a number")
            elif risk_score < 0 or risk_score > 100:
                errors.append("riskScore must be between 0 and 100")
        
        return len(errors) == 0, errors
    
    def remove_pii(self, text: str) -> str:
        """
        Removes personally identifiable information from text.
        
        Args:
            text: Input text potentially containing PII
            
        Returns:
            Sanitized text with PII masked
        """
        sanitized = text
        
        for pattern, replacement in self.PII_PATTERNS:
            sanitized = re.sub(pattern, replacement, sanitized, flags=re.IGNORECASE)
        
        return sanitized
    
    def validate_tone(self, text: str) -> tuple[str, List[str]]:
        """
        Validates tone and removes prohibited phrases.
        
        Args:
            text: Generated explanation text
            
        Returns:
            tuple: (validated_text, list_of_warnings)
        """
        validated = text
        warnings = []
        
        for phrase in self.PROHIBITED_PHRASES:
            pattern = re.compile(re.escape(phrase), re.IGNORECASE)
            if pattern.search(validated):
                warnings.append(f"Prohibited phrase detected: {phrase}")
                validated = pattern.sub('[content filtered for appropriate tone]', validated)
                logger.warning(f"Filtered prohibited phrase: {phrase}")
        
        return validated, warnings
    
    def detect_hallucination(self, explanation: str, alert_data: Dict[str, Any]) -> tuple[bool, List[str]]:
        """
        Detects potential hallucinations by cross-referencing with source data.
        
        Args:
            explanation: Generated explanation text
            alert_data: Original alert data
            
        Returns:
            tuple: (has_hallucination, list_of_issues)
        """
        issues = []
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
            issues.append(f"Potential hallucination: Unexpected numbers {suspicious_numbers}")
            logger.warning(f"Hallucination detected: {suspicious_numbers}")
        
        required_fields = ['alertId', 'accountId']
        for field in required_fields:
            if field in alert_data and alert_data[field]:
                value = str(alert_data[field])
                if value not in explanation and '****' not in explanation:
                    pass
        
        return len(issues) > 0, issues
    
    def validate_length(self, explanation: str, audience: str) -> tuple[bool, str]:
        """
        Validates explanation length based on audience.
        
        Args:
            explanation: Generated text
            audience: Target audience
            
        Returns:
            tuple: (is_valid, warning_message)
        """
        word_count = len(explanation.split())
        
        length_limits = {
            'customer': (50, 150),
            'staff': (100, 250),
            'technical': (150, 350),
            'executive': (75, 200)
        }
        
        min_words, max_words = length_limits.get(audience, (50, 300))
        
        if word_count < min_words:
            return False, f"Explanation too short ({word_count} words, minimum {min_words})"
        elif word_count > max_words:
            return False, f"Explanation too long ({word_count} words, maximum {max_words})"
        
        return True, ""
    
    def apply_all_guardrails(self, explanation: str, alert_data: Dict[str, Any], audience: str) -> Dict[str, Any]:
        """
        Applies all guardrails to the generated explanation.
        
        Args:
            explanation: Generated explanation text
            alert_data: Original alert data
            audience: Target audience
            
        Returns:
            Dictionary with validated text and metadata
        """
        validated = explanation
        warnings = []
        
        validated = self.remove_pii(validated)
        
        validated, tone_warnings = self.validate_tone(validated)
        warnings.extend(tone_warnings)
        
        has_hallucination, hallucination_issues = self.detect_hallucination(validated, alert_data)
        if has_hallucination:
            warnings.extend(hallucination_issues)
        
        length_valid, length_warning = self.validate_length(validated, audience)
        if not length_valid:
            warnings.append(length_warning)
        
        return {
            'validated_text': validated,
            'warnings': warnings,
            'passed_all_checks': len(warnings) == 0 and length_valid,
            'checks_performed': ['pii_removal', 'tone_validation', 'hallucination_detection', 'length_validation']
        }

guardrails = GuardrailsEngine()
