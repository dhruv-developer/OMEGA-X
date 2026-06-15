from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, List
from enum import Enum


class AnalysisStatus(str, Enum):
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


class RiskLevel(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class FraudIntent(str, Enum):
    CREDENTIAL_THEFT = "credential_theft"
    OTP_THEFT = "otp_theft"
    UPI_FRAUD = "upi_fraud"
    BANKING_TROJAN = "banking_trojan"
    INVESTMENT_SCAM = "investment_scam"
    LOAN_SCAM = "loan_scam"
    SPYWARE = "spyware"
    REMOTE_ACCESS = "remote_access"
    ACCOUNT_TAKEOVER = "account_takeover"
    DATA_EXFILTRATION = "data_exfiltration"
    BENIGN = "benign"


class APK(BaseModel):
    id: Optional[str] = None
    sha256: str
    filename: str
    upload_time: datetime = Field(default_factory=datetime.utcnow)
    file_size: int
    status: AnalysisStatus = AnalysisStatus.PENDING
    risk_score: float = 0.0
    risk_level: RiskLevel = RiskLevel.LOW
    fraud_intent: Optional[FraudIntent] = None
    fraud_dna: Optional[str] = None
    campaign_id: Optional[str] = None
    file_path: str
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }


class StaticAnalysisResult(BaseModel):
    apk_id: str
    permissions: List[str] = []
    activities: List[str] = []
    services: List[str] = []
    receivers: List[str] = []
    urls: List[str] = []
    ips: List[str] = []
    domains: List[str] = []
    certificates: List[dict] = []
    reflection_usage: bool = False
    dynamic_loading: bool = False
    native_libraries: List[str] = []
    dangerous_apis: List[str] = []
    accessibility_usage: bool = False
    sms_apis: List[str] = []
    clipboard_apis: List[str] = []
    screen_capture_apis: List[str] = []
    risk_flags: List[str] = []
    analysis_time: datetime = Field(default_factory=datetime.utcnow)


class DynamicAnalysisResult(BaseModel):
    apk_id: str
    behavior_events: List[dict] = []
    accessibility_events: List[dict] = []
    sms_access: List[dict] = []
    clipboard_monitoring: List[dict] = []
    screen_capture_attempts: List[dict] = []
    overlay_creation: List[dict] = []
    network_connections: List[dict] = []
    runtime_downloads: List[dict] = []
    file_writes: List[dict] = []
    permission_requests: List[dict] = []
    intent_triggers: List[dict] = []
    analysis_time: datetime = Field(default_factory=datetime.utcnow)


class BehaviorGraph(BaseModel):
    apk_id: str
    nodes: List[dict] = []
    relationships: List[dict] = []
    attack_paths: List[dict] = []
    created_at: datetime = Field(default_factory=datetime.utcnow)


class FraudDNA(BaseModel):
    apk_id: str
    fraud_dna: str
    permission_signature: str
    behavior_signature: str
    infrastructure_signature: str
    network_signature: str
    runtime_signature: str
    created_at: datetime = Field(default_factory=datetime.utcnow)


class Campaign(BaseModel):
    id: Optional[str] = None
    name: str
    threat_actor: Optional[str] = None
    first_seen: datetime = Field(default_factory=datetime.utcnow)
    last_seen: datetime = Field(default_factory=datetime.utcnow)
    apks: List[str] = []
    infrastructure: List[str] = []
    tactics: List[str] = []
    techniques: List[str] = []


class RiskForecast(BaseModel):
    apk_id: str
    threat_severity: float
    attack_probability: float
    victim_reach: int
    banking_impact: float
    expected_loss: float
    risk_score: float
    risk_level: RiskLevel
    fraud_scale: str
    priority_level: str
    recommended_action: str
    created_at: datetime = Field(default_factory=datetime.utcnow)


class TimelineEvent(BaseModel):
    timestamp: datetime
    event_type: str
    description: str
    details: dict = {}


class FraudTimeline(BaseModel):
    apk_id: str
    events: List[TimelineEvent] = []
    narrative: str = ""
    created_at: datetime = Field(default_factory=datetime.utcnow)


class AnalysisJob(BaseModel):
    id: Optional[str] = None
    apk_id: str
    status: AnalysisStatus = AnalysisStatus.PENDING
    created_at: datetime = Field(default_factory=datetime.utcnow)
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    error_message: Optional[str] = None
    progress: float = 0.0
    current_stage: str = ""
