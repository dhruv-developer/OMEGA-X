from typing import Dict, List
from groq import AsyncGroq
from app.core.config import settings


class AgentCoordinator:
    def __init__(self):
        self.client = AsyncGroq(api_key=settings.GROQ_API_KEY) if settings.GROQ_API_KEY else None
        self.agents = {
            "static_analyst": StaticAnalystAgent(),
            "dynamic_analyst": DynamicAnalystAgent(),
            "reverse_engineer": ReverseEngineerAgent(),
            "threat_intelligence": ThreatIntelligenceAgent(),
            "fraud_analyst": FraudAnalystAgent(),
            "executive_reporter": ExecutiveReporterAgent()
        }

    async def coordinate_analysis(self, analysis_data: Dict) -> Dict:
        """
        Coordinate multiple AI agents to analyze the APK and generate comprehensive report.
        """
        try:
            # Run each agent
            agent_results = {}
            
            for agent_name, agent in self.agents.items():
                agent_results[agent_name] = await agent.analyze(analysis_data)
            
            # Combine results
            combined_report = await self._combine_results(agent_results)
            
            return combined_report
            
        except Exception as e:
            print(f"Agent coordination error: {e}")
            return {"error": str(e)}

    async def _combine_results(self, agent_results: Dict) -> Dict:
        """
        Combine results from all agents into a comprehensive report.
        """
        combined = {
            "static_analysis": agent_results.get("static_analyst", {}),
            "dynamic_analysis": agent_results.get("dynamic_analyst", {}),
            "reverse_engineering": agent_results.get("reverse_engineer", {}),
            "threat_intelligence": agent_results.get("threat_intelligence", {}),
            "fraud_analysis": agent_results.get("fraud_analyst", {}),
            "executive_summary": agent_results.get("executive_reporter", {})
        }
        
        return combined


class BaseAgent:
    def __init__(self):
        self.client = AsyncGroq(api_key=settings.GROQ_API_KEY) if settings.GROQ_API_KEY else None

    async def analyze(self, analysis_data: Dict) -> Dict:
        raise NotImplementedError


class StaticAnalystAgent(BaseAgent):
    async def analyze(self, analysis_data: Dict) -> Dict:
        """
        Analyze static analysis results.
        """
        static_data = analysis_data.get("static_analysis", {})
        
        if self.client:
            try:
                prompt = f"""
Analyze the following static analysis results of an Android application:

Permissions: {static_data.get('permissions', [])}
Activities: {static_data.get('activities', [])}
Services: {static_data.get('services', [])}
Dangerous APIs: {static_data.get('dangerous_apis', [])}
Risk Flags: {static_data.get('risk_flags', [])}

Provide:
1. Key findings
2. Security concerns
3. Recommendations
"""
                response = await self.client.chat.completions.create(
                    model="llama3-70b-8192",
                    messages=[
                        {"role": "system", "content": "You are a static malware analysis expert."},
                        {"role": "user", "content": prompt}
                    ],
                    temperature=0.3
                )
                
                return {
                    "analysis": response.choices[0].message.content,
                    "findings": static_data.get("risk_flags", []),
                    "confidence": 0.85
                }
            except Exception as e:
                print(f"Groq API error in StaticAnalystAgent: {e}. Falling back to rule-based analysis.")
        
        return {
            "analysis": "Static analysis completed with rule-based findings",
            "findings": static_data.get("risk_flags", []),
            "confidence": 0.7
        }


class DynamicAnalystAgent(BaseAgent):
    async def analyze(self, analysis_data: Dict) -> Dict:
        """
        Analyze dynamic analysis results.
        """
        dynamic_data = analysis_data.get("dynamic_analysis", {})
        
        if self.client:
            try:
                prompt = f"""
Analyze the following dynamic analysis results of an Android application:

Behavior Events: {dynamic_data.get('behavior_events', [])}
Accessibility Events: {dynamic_data.get('accessibility_events', [])}
SMS Access: {dynamic_data.get('sms_access', [])}
Network Connections: {dynamic_data.get('network_connections', [])}

Provide:
1. Behavioral patterns
2. Suspicious activities
3. Runtime risks
"""
                response = await self.client.chat.completions.create(
                    model="llama3-70b-8192",
                    messages=[
                        {"role": "system", "content": "You are a dynamic malware analysis expert."},
                        {"role": "user", "content": prompt}
                    ],
                    temperature=0.3
                )
                
                return {
                    "analysis": response.choices[0].message.content,
                    "suspicious_activities": len(dynamic_data.get("behavior_events", [])),
                    "confidence": 0.85
                }
            except Exception as e:
                print(f"Groq API error in DynamicAnalystAgent: {e}. Falling back to default analysis.")
        
        return {
            "analysis": "Dynamic analysis completed",
            "suspicious_activities": len(dynamic_data.get("behavior_events", [])),
            "confidence": 0.7
        }


class ReverseEngineerAgent(BaseAgent):
    async def analyze(self, analysis_data: Dict) -> Dict:
        """
        Perform reverse engineering analysis.
        """
        static_data = analysis_data.get("static_analysis", {})
        
        findings = []
        
        # Check for obfuscation
        if static_data.get("reflection_usage"):
            findings.append("Code reflection detected - possible obfuscation")
        
        if static_data.get("dynamic_loading"):
            findings.append("Dynamic loading detected - potential payload hiding")
        
        if static_data.get("native_libraries"):
            findings.append(f"Native libraries found: {static_data.get('native_libraries')}")
        
        return {
            "analysis": "Reverse engineering analysis completed",
            "findings": findings,
            "obfuscation_detected": static_data.get("reflection_usage", False),
            "confidence": 0.8
        }


class ThreatIntelligenceAgent(BaseAgent):
    async def analyze(self, analysis_data: Dict) -> Dict:
        """
        Provide threat intelligence analysis.
        """
        static_data = analysis_data.get("static_analysis", {})
        campaign_data = analysis_data.get("campaign_attribution", {})
        
        intelligence = {
            "known_campaign": campaign_data.get("campaign"),
            "campaign_confidence": campaign_data.get("confidence"),
            "infrastructure": static_data.get("domains", []) + static_data.get("ips", []),
            "threat_level": "Unknown"
        }
        
        if campaign_data.get("confidence", 0) > 0.7:
            intelligence["threat_level"] = "High"
        elif campaign_data.get("confidence", 0) > 0.4:
            intelligence["threat_level"] = "Medium"
        else:
            intelligence["threat_level"] = "Low"
        
        return {
            "analysis": "Threat intelligence analysis completed",
            "intelligence": intelligence,
            "confidence": campaign_data.get("confidence", 0)
        }


class FraudAnalystAgent(BaseAgent):
    async def analyze(self, analysis_data: Dict) -> Dict:
        """
        Perform fraud analysis.
        """
        fraud_intent = analysis_data.get("fraud_intent", {})
        simulation = analysis_data.get("simulation_results", {})
        risk_forecast = analysis_data.get("risk_forecast", {})
        
        analysis = {
            "primary_intent": fraud_intent.get("intent"),
            "intent_confidence": fraud_intent.get("confidence"),
            "credential_theft_prob": simulation.get("credential_theft_probability"),
            "otp_theft_prob": simulation.get("otp_theft_probability"),
            "upi_fraud_prob": simulation.get("upi_fraud_probability"),
            "expected_loss": risk_forecast.get("expected_loss"),
            "risk_level": risk_forecast.get("risk_level")
        }
        
        return {
            "analysis": "Fraud analysis completed",
            "fraud_assessment": analysis,
            "confidence": fraud_intent.get("confidence", 0)
        }


class ExecutiveReporterAgent(BaseAgent):
    async def analyze(self, analysis_data: Dict) -> Dict:
        """
        Generate executive-level summary.
        """
        fraud_intent = analysis_data.get("fraud_intent", {})
        risk_forecast = analysis_data.get("risk_forecast", {})
        campaign_data = analysis_data.get("campaign_attribution", {})
        
        summary = f"""
EXECUTIVE SUMMARY

Fraud Intent: {fraud_intent.get('intent', 'Unknown')}
Confidence: {fraud_intent.get('confidence', 0):.1%}

Risk Level: {risk_forecast.get('risk_level', 'Unknown')}
Expected Loss: ₹{risk_forecast.get('expected_loss', 0):,.0f}
Priority: {risk_forecast.get('priority_level', 'Unknown')}

Campaign: {campaign_data.get('campaign', 'Unknown')}
Campaign Confidence: {campaign_data.get('confidence', 0):.1%}

Recommended Action: {risk_forecast.get('recommended_action', 'Monitor')}
"""
        
        return {
            "executive_summary": summary,
            "risk_level": risk_forecast.get("risk_level"),
            "priority": risk_forecast.get("priority_level"),
            "confidence": 0.9
        }


agent_coordinator = AgentCoordinator()
