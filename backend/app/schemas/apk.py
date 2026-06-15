from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, List
from app.models.apk import AnalysisStatus, RiskLevel, FraudIntent


class APKUploadResponse(BaseModel):
    apk_id: str
    sha256: str
    filename: str
    status: AnalysisStatus
    message: str


class APKResponse(BaseModel):
    id: str
    sha256: str
    filename: str
    upload_time: datetime
    file_size: int
    status: AnalysisStatus
    risk_score: float
    risk_level: RiskLevel
    fraud_intent: Optional[FraudIntent]
    fraud_dna: Optional[str]
    campaign_id: Optional[str]


class AnalysisRequest(BaseModel):
    apk_id: str


class AnalysisResponse(BaseModel):
    job_id: str
    apk_id: str
    status: AnalysisStatus
    message: str


class FraudIntentResponse(BaseModel):
    intent: FraudIntent
    confidence: float
    reasoning: str


class RiskForecastResponse(BaseModel):
    expected_loss: float
    fraud_scale: str
    risk_category: RiskLevel
    priority: str
    recommended_action: str


class SimilarAPKResponse(BaseModel):
    apk_id: str
    similarity: float
    cluster: str
    fraud_dna: Optional[str]
