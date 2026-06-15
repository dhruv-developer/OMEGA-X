from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, Dict, Any


class Report(BaseModel):
    id: Optional[str] = None
    apk_id: str
    report_type: str  # executive, technical, soc, fraud, customer_impact
    generated_at: datetime = Field(default_factory=datetime.utcnow)
    executive_summary: str = ""
    threat_overview: str = ""
    fraud_intent: str = ""
    timeline: str = ""
    campaign_attribution: str = ""
    financial_impact: str = ""
    recommended_actions: str = ""
    technical_details: Dict[str, Any] = {}
    risk_assessment: Dict[str, Any] = {}
