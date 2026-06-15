from typing import Dict
from app.models.apk import RiskLevel
from app.core.config import settings


class RiskForecastEngine:
    def __init__(self):
        self.thresholds = settings.RISK_THRESHOLDS

    async def forecast_risk(
        self,
        fraud_intent: str,
        simulation_results: Dict,
        static_analysis: Dict,
        dynamic_analysis: Dict
    ) -> Dict:
        """
        Calculate financial risk forecast based on analysis results.
        """
        try:
            # Calculate components
            threat_severity = self._calculate_threat_severity(fraud_intent, static_analysis, dynamic_analysis)
            attack_probability = self._calculate_attack_probability(simulation_results)
            victim_reach = self._estimate_victim_reach(static_analysis, dynamic_analysis)
            banking_impact = self._calculate_banking_impact(fraud_intent, simulation_results)
            
            # Calculate risk score
            risk_score = threat_severity * attack_probability * victim_reach * banking_impact
            
            # Normalize risk score
            normalized_risk = min(risk_score, 1.0)
            
            # Determine risk level
            risk_level = self._determine_risk_level(normalized_risk)
            
            # Calculate expected loss
            expected_loss = self._calculate_expected_loss(normalized_risk, victim_reach)
            
            # Determine fraud scale
            fraud_scale = self._determine_fraud_scale(victim_reach, expected_loss)
            
            # Determine priority
            priority = self._determine_priority(risk_level, fraud_scale)
            
            # Recommend action
            recommended_action = self._recommend_action(risk_level, priority)
            
            return {
                "threat_severity": threat_severity,
                "attack_probability": attack_probability,
                "victim_reach": victim_reach,
                "banking_impact": banking_impact,
                "risk_score": normalized_risk,
                "risk_level": risk_level,
                "expected_loss": expected_loss,
                "fraud_scale": fraud_scale,
                "priority_level": priority,
                "recommended_action": recommended_action
            }
            
        except Exception as e:
            print(f"Risk forecast error: {e}")
            return {
                "threat_severity": 0.0,
                "attack_probability": 0.0,
                "victim_reach": 0,
                "banking_impact": 0.0,
                "risk_score": 0.0,
                "risk_level": RiskLevel.LOW,
                "expected_loss": 0.0,
                "fraud_scale": "Small",
                "priority_level": "Low",
                "recommended_action": "Monitor"
            }

    def _calculate_threat_severity(self, fraud_intent: str, static_analysis: Dict, dynamic_analysis: Dict) -> float:
        """
        Calculate threat severity based on fraud intent and analysis results.
        """
        severity = 0.5  # Base severity
        
        # Adjust based on fraud intent
        intent_severity = {
            "credential_theft": 0.8,
            "otp_theft": 0.9,
            "upi_fraud": 0.85,
            "banking_trojan": 0.9,
            "investment_scam": 0.7,
            "loan_scam": 0.6,
            "spyware": 0.5,
            "remote_access": 0.7,
            "account_takeover": 0.85,
            "data_exfiltration": 0.6,
            "benign": 0.1
        }
        
        severity = intent_severity.get(fraud_intent, 0.5)
        
        # Increase severity based on risk flags
        risk_flags = static_analysis.get("risk_flags", [])
        severity += len(risk_flags) * 0.05
        
        # Increase severity based on dangerous APIs
        dangerous_apis = static_analysis.get("dangerous_apis", [])
        severity += len(dangerous_apis) * 0.03
        
        return min(severity, 1.0)

    def _calculate_attack_probability(self, simulation_results: Dict) -> float:
        """
        Calculate attack probability based on simulation results.
        """
        credential_theft_prob = simulation_results.get("credential_theft_probability", 0.0)
        otp_theft_prob = simulation_results.get("otp_theft_probability", 0.0)
        upi_fraud_prob = simulation_results.get("upi_fraud_probability", 0.0)
        fund_diversion_prob = simulation_results.get("fund_diversion_probability", 0.0)
        
        # Overall attack probability is the maximum of individual probabilities
        attack_prob = max(credential_theft_prob, otp_theft_prob, upi_fraud_prob, fund_diversion_prob)
        
        return attack_prob

    def _estimate_victim_reach(self, static_analysis: Dict, dynamic_analysis: Dict) -> int:
        """
        Estimate potential victim reach.
        """
        # This is a simplified estimation
        # In production, this would use threat intelligence and distribution data
        
        reach = 1000  # Base reach
        
        # Increase reach based on sophistication indicators
        if static_analysis.get("reflection_usage"):
            reach *= 1.5
        
        if static_analysis.get("dynamic_loading"):
            reach *= 1.3
        
        if len(static_analysis.get("domains", [])) > 5:
            reach *= 1.4
        
        if len(static_analysis.get("ips", [])) > 3:
            reach *= 1.2
        
        return int(reach)

    def _calculate_banking_impact(self, fraud_intent: str, simulation_results: Dict) -> float:
        """
        Calculate banking impact potential.
        """
        impact = 0.5  # Base impact
        
        # Adjust based on fraud intent
        intent_impact = {
            "credential_theft": 0.8,
            "otp_theft": 0.9,
            "upi_fraud": 0.95,
            "banking_trojan": 0.9,
            "investment_scam": 0.7,
            "loan_scam": 0.6,
            "spyware": 0.4,
            "remote_access": 0.6,
            "account_takeover": 0.85,
            "data_exfiltration": 0.5,
            "benign": 0.1
        }
        
        impact = intent_impact.get(fraud_intent, 0.5)
        
        # Adjust based on simulation results
        fund_diversion_prob = simulation_results.get("fund_diversion_probability", 0.0)
        if fund_diversion_prob > 0.7:
            impact *= 1.2
        
        return min(impact, 1.0)

    def _determine_risk_level(self, risk_score: float) -> RiskLevel:
        """
        Determine risk level based on risk score.
        """
        if risk_score >= self.thresholds["critical"]:
            return RiskLevel.CRITICAL
        elif risk_score >= self.thresholds["high"]:
            return RiskLevel.HIGH
        elif risk_score >= self.thresholds["medium"]:
            return RiskLevel.MEDIUM
        else:
            return RiskLevel.LOW

    def _calculate_expected_loss(self, risk_score: float, victim_reach: int) -> float:
        """
        Calculate expected financial loss.
        """
        # Average loss per victim (in INR)
        avg_loss_per_victim = 50000  # ₹50,000
        
        # Expected loss = risk_score * victim_reach * avg_loss_per_victim
        expected_loss = risk_score * victim_reach * avg_loss_per_victim
        
        return expected_loss

    def _determine_fraud_scale(self, victim_reach: int, expected_loss: float) -> str:
        """
        Determine fraud scale.
        """
        if expected_loss > 10000000:  # > ₹1 Crore
            return "Large"
        elif expected_loss > 1000000:  # > ₹10 Lakh
            return "Medium"
        else:
            return "Small"

    def _determine_priority(self, risk_level: RiskLevel, fraud_scale: str) -> str:
        """
        Determine response priority.
        """
        if risk_level == RiskLevel.CRITICAL:
            return "Immediate"
        elif risk_level == RiskLevel.HIGH:
            return "High"
        elif risk_level == RiskLevel.MEDIUM:
            return "Medium"
        else:
            return "Low"

    def _recommend_action(self, risk_level: RiskLevel, priority: str) -> str:
        """
        Recommend action based on risk level and priority.
        """
        if risk_level == RiskLevel.CRITICAL:
            return "Immediate customer notification, domain blocking, fraud rule updates, takedown initiation"
        elif risk_level == RiskLevel.HIGH:
            return "Customer alert, monitoring enhancement, investigation prioritization"
        elif risk_level == RiskLevel.MEDIUM:
            return "Monitor, investigate, prepare response"
        else:
            return "Monitor and log"


risk_forecast_engine = RiskForecastEngine()
