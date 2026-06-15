import hashlib
from typing import Dict
from datetime import datetime


class FraudDNAEngine:
    def __init__(self):
        pass

    def generate_fraud_dna(self, static_analysis: Dict, dynamic_analysis: Dict, behavior_graph: Dict) -> Dict:
        """
        Generate a unique Fraud DNA for the APK based on behavioral signatures.
        Format: FDNA-XXXX-XXXX
        """
        try:
            # Extract signature components
            permission_signature = self._generate_permission_signature(static_analysis)
            behavior_signature = self._generate_behavior_signature(dynamic_analysis)
            infrastructure_signature = self._generate_infrastructure_signature(static_analysis)
            network_signature = self._generate_network_signature(static_analysis, dynamic_analysis)
            runtime_signature = self._generate_runtime_signature(dynamic_analysis)
            
            # Combine signatures to create Fraud DNA
            combined = f"{permission_signature}{behavior_signature}{infrastructure_signature}{network_signature}{runtime_signature}"
            fraud_dna = f"FDNA-{combined[:4].upper()}-{combined[4:8].upper()}"
            
            return {
                "fraud_dna": fraud_dna,
                "permission_signature": permission_signature,
                "behavior_signature": behavior_signature,
                "infrastructure_signature": infrastructure_signature,
                "network_signature": network_signature,
                "runtime_signature": runtime_signature,
                "created_at": datetime.utcnow()
            }
            
        except Exception as e:
            print(f"Fraud DNA generation error: {e}")
            return {
                "fraud_dna": "FDNA-UNKNOWN-UNKNOWN",
                "permission_signature": "",
                "behavior_signature": "",
                "infrastructure_signature": "",
                "network_signature": "",
                "runtime_signature": "",
                "created_at": datetime.utcnow()
            }

    def _generate_permission_signature(self, static_analysis: Dict) -> str:
        """
        Generate signature based on permissions.
        """
        permissions = static_analysis.get("permissions", [])
        permissions_str = ",".join(sorted(permissions))
        return hashlib.md5(permissions_str.encode()).hexdigest()[:8]

    def _generate_behavior_signature(self, dynamic_analysis: Dict) -> str:
        """
        Generate signature based on runtime behavior.
        """
        behavior_events = dynamic_analysis.get("behavior_events", [])
        events_str = "|".join([f"{e.get('event_type')}:{e.get('description')}" for e in behavior_events])
        return hashlib.md5(events_str.encode()).hexdigest()[:8]

    def _generate_infrastructure_signature(self, static_analysis: Dict) -> str:
        """
        Generate signature based on infrastructure indicators.
        """
        domains = static_analysis.get("domains", [])
        ips = static_analysis.get("ips", [])
        certificates = static_analysis.get("certificates", [])
        
        infra_str = f"{','.join(sorted(domains))}{','.join(sorted(ips))}{str(certificates)}"
        return hashlib.md5(infra_str.encode()).hexdigest()[:8]

    def _generate_network_signature(self, static_analysis: Dict, dynamic_analysis: Dict) -> str:
        """
        Generate signature based on network activity.
        """
        urls = static_analysis.get("urls", [])
        network_connections = dynamic_analysis.get("network_connections", [])
        
        network_str = f"{','.join(sorted(urls))}{str(network_connections)}"
        return hashlib.md5(network_str.encode()).hexdigest()[:8]

    def _generate_runtime_signature(self, dynamic_analysis: Dict) -> str:
        """
        Generate signature based on runtime characteristics.
        """
        accessibility_events = dynamic_analysis.get("accessibility_events", [])
        sms_access = dynamic_analysis.get("sms_access", [])
        overlay_creation = dynamic_analysis.get("overlay_creation", [])
        
        runtime_str = f"{len(accessibility_events)}{len(sms_access)}{len(overlay_creation)}"
        return hashlib.md5(runtime_str.encode()).hexdigest()[:8]


fraud_dna_engine = FraudDNAEngine()
