from typing import Dict, List
from app.models.apk import FraudIntent
from groq import AsyncGroq
from app.core.config import settings


class FraudIntentEngine:
    def __init__(self):
        self.client = AsyncGroq(api_key=settings.GROQ_API_KEY) if settings.GROQ_API_KEY else None
        self.intent_labels = [
            "credential_theft",
            "otp_theft",
            "upi_fraud",
            "banking_trojan",
            "investment_scam",
            "loan_scam",
            "spyware",
            "remote_access",
            "account_takeover",
            "data_exfiltration",
            "benign"
        ]

    async def predict_intent(self, static_analysis: Dict, dynamic_analysis: Dict) -> Dict:
        """
        Predict fraud intent using AI analysis of static and dynamic analysis results.
        """
        try:
            # Prepare analysis data for AI
            analysis_data = {
                "permissions": static_analysis.get("permissions", []),
                "dangerous_apis": static_analysis.get("dangerous_apis", []),
                "risk_flags": static_analysis.get("risk_flags", []),
                "accessibility_usage": static_analysis.get("accessibility_usage", False),
                "sms_apis": static_analysis.get("sms_apis", []),
                "behavior_events": dynamic_analysis.get("behavior_events", []),
                "accessibility_events": dynamic_analysis.get("accessibility_events", []),
                "sms_access": dynamic_analysis.get("sms_access", []),
                "network_connections": dynamic_analysis.get("network_connections", [])
            }
            
            # Use AI to predict intent
            if self.client:
                result = await self._ai_predict_intent(analysis_data)
            else:
                result = await self._rule_based_predict(analysis_data)
            
            return result
            
        except Exception as e:
            print(f"Fraud intent prediction error: {e}")
            return {"intent": FraudIntent.BENIGN, "confidence": 0.0, "reasoning": "Analysis failed"}

    async def _ai_predict_intent(self, analysis_data: Dict) -> Dict:
        """
        Use AI to predict fraud intent.
        """
        prompt = self._build_intent_prompt(analysis_data)
        
        response = await self.client.chat.completions.create(
            model="llama3-70b-8192",
            messages=[
                {"role": "system", "content": "You are a malware analysis expert specializing in banking fraud detection."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3
        )
        
        # Parse response (simplified - in production would be more robust)
        content = response.choices[0].message.content
        
        # Extract intent and confidence from response
        intent = FraudIntent.BENIGN
        confidence = 0.5
        reasoning = content
        
        # Simple keyword matching for MVP
        content_lower = content.lower()
        if "credential" in content_lower or "login" in content_lower:
            intent = FraudIntent.CREDENTIAL_THEFT
            confidence = 0.85
        elif "otp" in content_lower:
            intent = FraudIntent.OTP_THEFT
            confidence = 0.90
        elif "upi" in content_lower:
            intent = FraudIntent.UPI_FRAUD
            confidence = 0.88
        elif "banking" in content_lower:
            intent = FraudIntent.BANKING_TROJAN
            confidence = 0.87
        elif "investment" in content_lower:
            intent = FraudIntent.INVESTMENT_SCAM
            confidence = 0.82
        elif "loan" in content_lower:
            intent = FraudIntent.LOAN_SCAM
            confidence = 0.80
        elif "spy" in content_lower:
            intent = FraudIntent.SPYWARE
            confidence = 0.75
        elif "remote" in content_lower:
            intent = FraudIntent.REMOTE_ACCESS
            confidence = 0.78
        
        return {
            "intent": intent,
            "confidence": confidence,
            "reasoning": reasoning
        }

    async def _rule_based_predict(self, analysis_data: Dict) -> Dict:
        """
        Rule-based intent prediction as fallback.
        """
        permissions = analysis_data.get("permissions", [])
        dangerous_apis = analysis_data.get("dangerous_apis", [])
        risk_flags = analysis_data.get("risk_flags", [])
        accessibility_events = analysis_data.get("accessibility_events", [])
        sms_access = analysis_data.get("sms_access", [])
        
        intent = FraudIntent.BENIGN
        confidence = 0.5
        reasoning = []
        
        # Check for OTP theft indicators
        if any("SMS" in perm for perm in permissions) and sms_access:
            intent = FraudIntent.OTP_THEFT
            confidence = 0.85
            reasoning.append("SMS permission with SMS access detected")
        
        # Check for credential theft indicators
        if analysis_data.get("accessibility_usage") and accessibility_events:
            intent = FraudIntent.CREDENTIAL_THEFT
            confidence = 0.90
            reasoning.append("Accessibility service abuse detected")
        
        # Check for banking trojan indicators
        if "banking" in str(permissions).lower() or "banking" in str(dangerous_apis).lower():
            intent = FraudIntent.BANKING_TROJAN
            confidence = 0.88
            reasoning.append("Banking-related APIs detected")
        
        # Check for spyware indicators
        if any("RECORD_AUDIO" in perm for perm in permissions):
            intent = FraudIntent.SPYWARE
            confidence = 0.75
            reasoning.append("Audio recording permission detected")
        
        return {
            "intent": intent,
            "confidence": confidence,
            "reasoning": "; ".join(reasoning) if reasoning else "No specific fraud indicators detected"
        }

    def _build_intent_prompt(self, analysis_data: Dict) -> str:
        """
        Build prompt for AI intent prediction.
        """
        prompt = f"""
Analyze the following Android application and determine its fraud intent.

Permissions: {analysis_data.get('permissions', [])}
Dangerous APIs: {analysis_data.get('dangerous_apis', [])}
Risk Flags: {analysis_data.get('risk_flags', [])}
Accessibility Usage: {analysis_data.get('accessibility_usage', False)}
SMS APIs: {analysis_data.get('sms_apis', [])}
Behavior Events: {analysis_data.get('behavior_events', [])}
Accessibility Events: {analysis_data.get('accessibility_events', [])}
SMS Access: {analysis_data.get('sms_access', [])}
Network Connections: {analysis_data.get('network_connections', [])}

Possible intents:
- credential_theft: Stealing login credentials
- otp_theft: Intercepting OTP messages
- upi_fraud: Manipulating UPI transactions
- banking_trojan: Targeting banking applications
- investment_scam: Fake investment schemes
- loan_scam: Fake loan applications
- spyware: Surveillance and data collection
- remote_access: Remote device control
- account_takeover: Taking over user accounts
- data_exfiltration: Stealing sensitive data
- benign: No malicious intent detected

Provide:
1. Primary intent
2. Confidence level (0-1)
3. Reasoning for your conclusion
"""
        return prompt


fraud_intent_engine = FraudIntentEngine()
