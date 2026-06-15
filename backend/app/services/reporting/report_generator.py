from typing import Dict
from groq import AsyncGroq
from app.core.config import settings


class ReportGenerator:
    def __init__(self):
        self.client = AsyncGroq(api_key=settings.GROQ_API_KEY) if settings.GROQ_API_KEY else None

    async def generate_report(self, analysis_data: Dict, report_type: str = "executive") -> Dict:
        """
        Generate comprehensive fraud intelligence report.
        """
        try:
            if report_type == "executive":
                return await self._generate_executive_report(analysis_data)
            elif report_type == "technical":
                return await self._generate_technical_report(analysis_data)
            elif report_type == "soc":
                return await self._generate_soc_report(analysis_data)
            elif report_type == "fraud":
                return await self._generate_fraud_report(analysis_data)
            else:
                return await self._generate_executive_report(analysis_data)
                
        except Exception as e:
            print(f"Report generation error: {e}")
            return {"error": str(e)}

    async def _generate_executive_report(self, analysis_data: Dict) -> Dict:
        """
        Generate executive-level report for leadership.
        """
        fraud_intent = analysis_data.get("fraud_intent", {})
        risk_forecast = analysis_data.get("risk_forecast", {})
        campaign_data = analysis_data.get("campaign_attribution", {})
        timeline = analysis_data.get("timeline", {})
        
        executive_summary = f"""
# OMEGA-X Executive Fraud Intelligence Report

## Executive Summary

This application has been analyzed and classified as a potential fraud threat.

**Fraud Intent:** {fraud_intent.get('intent', 'Unknown')}
**Confidence:** {fraud_intent.get('confidence', 0):.1%}

## Risk Assessment

**Risk Level:** {risk_forecast.get('risk_level', 'Unknown')}
**Expected Financial Loss:** ₹{risk_forecast.get('expected_loss', 0):,.0f}
**Priority Level:** {risk_forecast.get('priority_level', 'Unknown')}

## Threat Overview

{self._generate_threat_overview(analysis_data)}

## Recommended Actions

{risk_forecast.get('recommended_action', 'Monitor and investigate')}

## Campaign Attribution

{campaign_data.get('campaign', 'No known campaign')} (Confidence: {campaign_data.get('confidence', 0):.1%})
"""
        
        return {
            "report_type": "executive",
            "executive_summary": executive_summary,
            "threat_overview": self._generate_threat_overview(analysis_data),
            "fraud_intent": fraud_intent.get('intent'),
            "financial_impact": f"₹{risk_forecast.get('expected_loss', 0):,.0f}",
            "recommended_actions": risk_forecast.get('recommended_action'),
            "campaign_attribution": campaign_data.get('campaign'),
            "generated_at": analysis_data.get('generated_at')
        }

    async def _generate_technical_report(self, analysis_data: Dict) -> Dict:
        """
        Generate technical report for security analysts.
        """
        static_analysis = analysis_data.get("static_analysis", {})
        dynamic_analysis = analysis_data.get("dynamic_analysis", {})
        fraud_dna = analysis_data.get("fraud_dna", {})
        
        technical_report = f"""
# OMEGA-X Technical Analysis Report

## Static Analysis

**Permissions:** {len(static_analysis.get('permissions', []))}
**Dangerous APIs:** {', '.join(static_analysis.get('dangerous_apis', []))}
**Risk Flags:** {', '.join(static_analysis.get('risk_flags', []))}

## Dynamic Analysis

**Behavior Events:** {len(dynamic_analysis.get('behavior_events', []))}
**Accessibility Events:** {len(dynamic_analysis.get('accessibility_events', []))}
**SMS Access:** {len(dynamic_analysis.get('sms_access', []))}

## Fraud DNA

**Fraud DNA:** {fraud_dna.get('fraud_dna', 'Unknown')}
**Permission Signature:** {fraud_dna.get('permission_signature', 'Unknown')}
**Behavior Signature:** {fraud_dna.get('behavior_signature', 'Unknown')}
"""
        
        return {
            "report_type": "technical",
            "technical_details": technical_report,
            "static_analysis": static_analysis,
            "dynamic_analysis": dynamic_analysis,
            "fraud_dna": fraud_dna,
            "generated_at": analysis_data.get('generated_at')
        }

    async def _generate_soc_report(self, analysis_data: Dict) -> Dict:
        """
        Generate SOC report for security operations center.
        """
        static_analysis = analysis_data.get("static_analysis", {})
        campaign_data = analysis_data.get("campaign_attribution", {})
        
        indicators = {
            "domains": static_analysis.get("domains", []),
            "ips": static_analysis.get("ips", []),
            "urls": static_analysis.get("urls", []),
            "certificates": static_analysis.get("certificates", [])
        }
        
        soc_report = f"""
# OMEGA-X SOC Report

## Indicators of Compromise

**Domains:** {', '.join(indicators['domains'])}
**IPs:** {', '.join(indicators['ips'])}
**URLs:** {', '.join(indicators['urls'][:5])}

## Campaign Information

**Campaign:** {campaign_data.get('campaign', 'Unknown')}
**Confidence:** {campaign_data.get('confidence', 0):.1%}

## Recommended IOC Actions

1. Block identified domains
2. Monitor IPs
3. Update firewall rules
4. Alert affected customers
"""
        
        return {
            "report_type": "soc",
            "indicators_of_compromise": indicators,
            "campaign_information": campaign_data,
            "recommended_actions": soc_report,
            "generated_at": analysis_data.get('generated_at')
        }

    async def _generate_fraud_report(self, analysis_data: Dict) -> Dict:
        """
        Generate fraud report for fraud team.
        """
        fraud_intent = analysis_data.get("fraud_intent", {})
        simulation = analysis_data.get("simulation_results", {})
        risk_forecast = analysis_data.get("risk_forecast", {})
        timeline = analysis_data.get("timeline", {})
        
        fraud_report = f"""
# OMEGA-X Fraud Analysis Report

## Fraud Intent

**Primary Intent:** {fraud_intent.get('intent', 'Unknown')}
**Confidence:** {fraud_intent.get('confidence', 0):.1%}
**Reasoning:** {fraud_intent.get('reasoning', 'N/A')}

## Fraud Simulation Results

**Credential Theft Probability:** {simulation.get('credential_theft_probability', 0):.1%}
**OTP Theft Probability:** {simulation.get('otp_theft_probability', 0):.1%}
**UPI Fraud Probability:** {simulation.get('upi_fraud_probability', 0):.1%}
**Fund Diversion Probability:** {simulation.get('fund_diversion_probability', 0):.1%}

## Timeline

{timeline.get('narrative', 'No timeline available')}

## Financial Impact

**Expected Loss:** ₹{risk_forecast.get('expected_loss', 0):,.0f}
**Victim Reach:** {risk_forecast.get('victim_reach', 0):,}
**Fraud Scale:** {risk_forecast.get('fraud_scale', 'Unknown')}
"""
        
        return {
            "report_type": "fraud",
            "fraud_intent": fraud_intent,
            "simulation_results": simulation,
            "timeline": timeline,
            "financial_impact": risk_forecast,
            "generated_at": analysis_data.get('generated_at')
        }

    def _generate_threat_overview(self, analysis_data: Dict) -> str:
        """
        Generate threat overview section.
        """
        fraud_intent = analysis_data.get("fraud_intent", {})
        static_analysis = analysis_data.get("static_analysis", {})
        dynamic_analysis = analysis_data.get("dynamic_analysis", {})
        
        overview = f"""
The application demonstrates characteristics consistent with {fraud_intent.get('intent', 'malicious')} behavior.

Key indicators:
- {len(static_analysis.get('permissions', []))} permissions requested
- {len(static_analysis.get('dangerous_apis', []))} dangerous APIs detected
- {len(dynamic_analysis.get('behavior_events', []))} behavior events captured
- {len(dynamic_analysis.get('accessibility_events', []))} accessibility events detected

The application exhibits {'high' if fraud_intent.get('confidence', 0) > 0.7 else 'moderate'} confidence of fraudulent intent.
"""
        return overview


report_generator = ReportGenerator()
