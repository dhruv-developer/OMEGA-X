from typing import Dict, List, Optional
from app.database.mongodb import mongodb


class CampaignAttributionEngine:
    def __init__(self):
        pass

    async def attribute_to_campaign(self, fraud_dna: str, static_analysis: Dict, dynamic_analysis: Dict) -> Dict:
        """
        Attribute APK to a known fraud campaign based on similarity.
        """
        try:
            db = mongodb.get_database()
            
            # Get all existing campaigns
            campaigns = await db.campaigns.find().to_list(length=100)
            
            if not campaigns:
                return {
                    "campaign": None,
                    "confidence": 0.0,
                    "reasoning": "No existing campaigns found"
                }
            
            # Compare with each campaign
            best_match = None
            best_confidence = 0.0
            
            for campaign in campaigns:
                similarity = await self._calculate_campaign_similarity(
                    fraud_dna,
                    static_analysis,
                    dynamic_analysis,
                    campaign
                )
                
                if similarity > best_confidence:
                    best_confidence = similarity
                    best_match = campaign
            
            if best_match and best_confidence > 0.7:
                return {
                    "campaign": best_match.get("name"),
                    "campaign_id": str(best_match["_id"]),
                    "confidence": best_confidence,
                    "reasoning": f"High similarity ({best_confidence:.2f}) to campaign {best_match.get('name')}"
                }
            else:
                return {
                    "campaign": None,
                    "confidence": best_confidence,
                    "reasoning": "No matching campaign found above threshold"
                }
            
        except Exception as e:
            print(f"Campaign attribution error: {e}")
            return {
                "campaign": None,
                "confidence": 0.0,
                "reasoning": "Attribution failed"
            }

    async def _calculate_campaign_similarity(
        self,
        fraud_dna: str,
        static_analysis: Dict,
        dynamic_analysis: Dict,
        campaign: Dict
    ) -> float:
        """
        Calculate similarity score between APK and campaign.
        """
        similarity_score = 0.0
        
        # Certificate similarity
        cert_similarity = self._certificate_similarity(static_analysis, campaign)
        similarity_score += cert_similarity * 0.25
        
        # Domain similarity
        domain_similarity = self._domain_similarity(static_analysis, campaign)
        similarity_score += domain_similarity * 0.25
        
        # IP similarity
        ip_similarity = self._ip_similarity(static_analysis, campaign)
        similarity_score += ip_similarity * 0.15
        
        # Behavior similarity
        behavior_similarity = self._behavior_similarity(dynamic_analysis, campaign)
        similarity_score += behavior_similarity * 0.20
        
        # Infrastructure similarity
        infra_similarity = self._infrastructure_similarity(static_analysis, campaign)
        similarity_score += infra_similarity * 0.15
        
        return similarity_score

    def _certificate_similarity(self, static_analysis: Dict, campaign: Dict) -> float:
        """
        Compare certificate similarity.
        """
        apk_certs = static_analysis.get("certificates", [])
        campaign_certs = campaign.get("certificates", [])
        
        if not apk_certs or not campaign_certs:
            return 0.0
        
        # Simple comparison - check if any certificates match
        for apk_cert in apk_certs:
            for campaign_cert in campaign_certs:
                if apk_cert.get("issuer") == campaign_cert.get("issuer"):
                    return 1.0
        
        return 0.0

    def _domain_similarity(self, static_analysis: Dict, campaign: Dict) -> float:
        """
        Compare domain similarity.
        """
        apk_domains = set(static_analysis.get("domains", []))
        campaign_domains = set(campaign.get("infrastructure", []))
        
        if not apk_domains or not campaign_domains:
            return 0.0
        
        intersection = apk_domains.intersection(campaign_domains)
        union = apk_domains.union(campaign_domains)
        
        return len(intersection) / len(union) if union else 0.0

    def _ip_similarity(self, static_analysis: Dict, campaign: Dict) -> float:
        """
        Compare IP similarity.
        """
        apk_ips = set(static_analysis.get("ips", []))
        campaign_ips = set(campaign.get("ips", []))
        
        if not apk_ips or not campaign_ips:
            return 0.0
        
        intersection = apk_ips.intersection(campaign_ips)
        union = apk_ips.union(campaign_ips)
        
        return len(intersection) / len(union) if union else 0.0

    def _behavior_similarity(self, dynamic_analysis: Dict, campaign: Dict) -> float:
        """
        Compare behavior similarity.
        """
        apk_behaviors = set([e.get("event_type") for e in dynamic_analysis.get("behavior_events", [])])
        campaign_behaviors = set(campaign.get("behaviors", []))
        
        if not apk_behaviors or not campaign_behaviors:
            return 0.0
        
        intersection = apk_behaviors.intersection(campaign_behaviors)
        union = apk_behaviors.union(campaign_behaviors)
        
        return len(intersection) / len(union) if union else 0.0

    def _infrastructure_similarity(self, static_analysis: Dict, campaign: Dict) -> float:
        """
        Compare infrastructure similarity.
        """
        # Combine domains and IPs for infrastructure comparison
        apk_infra = set(static_analysis.get("domains", []) + static_analysis.get("ips", []))
        campaign_infra = set(campaign.get("infrastructure", []))
        
        if not apk_infra or not campaign_infra:
            return 0.0
        
        intersection = apk_infra.intersection(campaign_infra)
        union = apk_infra.union(campaign_infra)
        
        return len(intersection) / len(union) if union else 0.0


campaign_attribution_engine = CampaignAttributionEngine()
