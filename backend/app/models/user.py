from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, List
from enum import Enum


class UserRole(str, Enum):
    ADMIN = "admin"
    ANALYST = "analyst"
    FRAUD_TEAM = "fraud_team"
    SOC = "soc"
    EXECUTIVE = "executive"
    VIEWER = "viewer"


class User(BaseModel):
    id: Optional[str] = None
    email: str
    username: str
    full_name: Optional[str] = None
    role: UserRole = UserRole.VIEWER
    organization_id: Optional[str] = None
    team_id: Optional[str] = None
    is_active: bool = True
    created_at: datetime = Field(default_factory=datetime.utcnow)
    last_login: Optional[datetime] = None


class Organization(BaseModel):
    id: Optional[str] = None
    name: str
    plan: str = "enterprise"
    max_users: int = 100
    max_apks_per_day: int = 1000
    created_at: datetime = Field(default_factory=datetime.utcnow)
