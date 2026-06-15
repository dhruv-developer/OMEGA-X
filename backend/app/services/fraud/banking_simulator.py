from typing import Dict
from app.models.apk import FraudIntent


class BankingFraudSimulator:
    def __init__(self):
        self.simulation_scenarios = [
            "login",
            "otp_verification",
            "upi_transaction",
            "fund_transfer",
            "beneficiary_addition"
        ]

    async def simulate_fraud(self, static_analysis: Dict, dynamic_analysis: Dict, fraud_intent: FraudIntent) -> Dict:
        """
        Simulate banking fraud scenarios to understand actual fraud capability.
        """
        try:
            simulation_results = {}
            
            # Simulate each scenario
            for scenario in self.simulation_scenarios:
                simulation_results[scenario] = await self._simulate_scenario(
                    scenario,
                    static_analysis,
                    dynamic_analysis,
                    fraud_intent
                )
            
            # Calculate overall probabilities
            credential_theft_prob = self._calculate_credential_theft_probability(simulation_results)
            otp_theft_prob = self._calculate_otp_theft_probability(simulation_results)
            upi_fraud_prob = self._calculate_upi_fraud_probability(simulation_results)
            fund_diversion_prob = self._calculate_fund_diversion_probability(simulation_results)
            
            return {
                "credential_theft_probability": credential_theft_prob,
                "otp_theft_probability": otp_theft_prob,
                "upi_fraud_probability": upi_fraud_prob,
                "fund_diversion_probability": fund_diversion_prob,
                "expected_attack_success_rate": max(credential_theft_prob, otp_theft_prob, upi_fraud_prob),
                "simulation_results": simulation_results
            }
            
        except Exception as e:
            print(f"Banking simulation error: {e}")
            return {
                "credential_theft_probability": 0.0,
                "otp_theft_probability": 0.0,
                "upi_fraud_probability": 0.0,
                "fund_diversion_probability": 0.0,
                "expected_attack_success_rate": 0.0,
                "simulation_results": {}
            }

    async def _simulate_scenario(self, scenario: str, static_analysis: Dict, dynamic_analysis: Dict, fraud_intent: FraudIntent) -> Dict:
        """
        Simulate a specific banking scenario.
        """
        result = {
            "scenario": scenario,
            "success": False,
            "risk_factors": [],
            "probability": 0.0
        }
        
        if scenario == "login":
            result = await self._simulate_login(static_analysis, dynamic_analysis, fraud_intent)
        elif scenario == "otp_verification":
            result = await self._simulate_otp(static_analysis, dynamic_analysis, fraud_intent)
        elif scenario == "upi_transaction":
            result = await self._simulate_upi(static_analysis, dynamic_analysis, fraud_intent)
        elif scenario == "fund_transfer":
            result = await self._simulate_transfer(static_analysis, dynamic_analysis, fraud_intent)
        elif scenario == "beneficiary_addition":
            result = await self._simulate_beneficiary(static_analysis, dynamic_analysis, fraud_intent)
        
        return result

    async def _simulate_login(self, static_analysis: Dict, dynamic_analysis: Dict, fraud_intent: FraudIntent) -> Dict:
        """
        Simulate login credential theft.
        """
        risk_factors = []
        probability = 0.0
        
        # Check for accessibility abuse
        if static_analysis.get("accessibility_usage"):
            risk_factors.append("Accessibility service can capture login fields")
            probability += 0.4
        
        # Check for overlay attacks
        if dynamic_analysis.get("overlay_creation"):
            risk_factors.append("Overlay attacks can create fake login screens")
            probability += 0.3
        
        # Check for screen capture
        if static_analysis.get("screen_capture_apis"):
            risk_factors.append("Screen capture can record login screens")
            probability += 0.2
        
        # Check for clipboard monitoring
        if static_analysis.get("clipboard_apis"):
            risk_factors.append("Clipboard monitoring can capture copied credentials")
            probability += 0.1
        
        probability = min(probability, 1.0)
        
        return {
            "scenario": "login",
            "success": probability > 0.5,
            "risk_factors": risk_factors,
            "probability": probability
        }

    async def _simulate_otp(self, static_analysis: Dict, dynamic_analysis: Dict, fraud_intent: FraudIntent) -> Dict:
        """
        Simulate OTP interception.
        """
        risk_factors = []
        probability = 0.0
        
        # Check for SMS access
        if dynamic_analysis.get("sms_access"):
            risk_factors.append("SMS access can intercept OTP messages")
            probability += 0.5
        
        # Check for SMS permissions
        sms_permissions = [p for p in static_analysis.get("permissions", []) if "SMS" in p]
        if sms_permissions:
            risk_factors.append(f"SMS permissions: {sms_permissions}")
            probability += 0.3
        
        # Check for notification access
        if static_analysis.get("accessibility_usage"):
            risk_factors.append("Accessibility can read notifications")
            probability += 0.2
        
        probability = min(probability, 1.0)
        
        return {
            "scenario": "otp_verification",
            "success": probability > 0.5,
            "risk_factors": risk_factors,
            "probability": probability
        }

    async def _simulate_upi(self, static_analysis: Dict, dynamic_analysis: Dict, fraud_intent: FraudIntent) -> Dict:
        """
        Simulate UPI fraud.
        """
        risk_factors = []
        probability = 0.0
        
        # Check if intent is UPI fraud
        if fraud_intent == FraudIntent.UPI_FRAUD:
            risk_factors.append("Fraud intent indicates UPI fraud")
            probability += 0.4
        
        # Check for accessibility
        if static_analysis.get("accessibility_usage"):
            risk_factors.append("Accessibility can manipulate UPI apps")
            probability += 0.3
        
        # Check for overlay
        if dynamic_analysis.get("overlay_creation"):
            risk_factors.append("Overlay can create fake UPI screens")
            probability += 0.3
        
        probability = min(probability, 1.0)
        
        return {
            "scenario": "upi_transaction",
            "success": probability > 0.5,
            "risk_factors": risk_factors,
            "probability": probability
        }

    async def _simulate_transfer(self, static_analysis: Dict, dynamic_analysis: Dict, fraud_intent: FraudIntent) -> Dict:
        """
        Simulate fund transfer manipulation.
        """
        risk_factors = []
        probability = 0.0
        
        # Check for accessibility
        if static_analysis.get("accessibility_usage"):
            risk_factors.append("Accessibility can automate transfers")
            probability += 0.4
        
        # Check for overlay
        if dynamic_analysis.get("overlay_creation"):
            risk_factors.append("Overlay can modify transfer details")
            probability += 0.3
        
        # Check for automation
        if dynamic_analysis.get("behavior_events"):
            auto_events = [e for e in dynamic_analysis["behavior_events"] if "auto" in str(e).lower()]
            if auto_events:
                risk_factors.append("Automation capabilities detected")
                probability += 0.3
        
        probability = min(probability, 1.0)
        
        return {
            "scenario": "fund_transfer",
            "success": probability > 0.5,
            "risk_factors": risk_factors,
            "probability": probability
        }

    async def _simulate_beneficiary(self, static_analysis: Dict, dynamic_analysis: Dict, fraud_intent: FraudIntent) -> Dict:
        """
        Simulate beneficiary addition.
        """
        risk_factors = []
        probability = 0.0
        
        # Check for accessibility
        if static_analysis.get("accessibility_usage"):
            risk_factors.append("Accessibility can add beneficiaries")
            probability += 0.5
        
        # Check for overlay
        if dynamic_analysis.get("overlay_creation"):
            risk_factors.append("Overlay can hide beneficiary addition")
            probability += 0.3
        
        # Check for form filling
        if dynamic_analysis.get("accessibility_events"):
            risk_factors.append("Can fill forms automatically")
            probability += 0.2
        
        probability = min(probability, 1.0)
        
        return {
            "scenario": "beneficiary_addition",
            "success": probability > 0.5,
            "risk_factors": risk_factors,
            "probability": probability
        }

    def _calculate_credential_theft_probability(self, simulation_results: Dict) -> float:
        """Calculate overall credential theft probability."""
        login_prob = simulation_results.get("login", {}).get("probability", 0.0)
        return login_prob

    def _calculate_otp_theft_probability(self, simulation_results: Dict) -> float:
        """Calculate overall OTP theft probability."""
        otp_prob = simulation_results.get("otp_verification", {}).get("probability", 0.0)
        return otp_prob

    def _calculate_upi_fraud_probability(self, simulation_results: Dict) -> float:
        """Calculate overall UPI fraud probability."""
        upi_prob = simulation_results.get("upi_transaction", {}).get("probability", 0.0)
        transfer_prob = simulation_results.get("fund_transfer", {}).get("probability", 0.0)
        return max(upi_prob, transfer_prob)

    def _calculate_fund_diversion_probability(self, simulation_results: Dict) -> float:
        """Calculate overall fund diversion probability."""
        beneficiary_prob = simulation_results.get("beneficiary_addition", {}).get("probability", 0.0)
        transfer_prob = simulation_results.get("fund_transfer", {}).get("probability", 0.0)
        return (beneficiary_prob + transfer_prob) / 2


banking_simulator = BankingFraudSimulator()
