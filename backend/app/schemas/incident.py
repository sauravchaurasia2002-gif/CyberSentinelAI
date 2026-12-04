
from datetime import datetime
from typing import Optional, Literal

from pydantic import BaseModel, Field


class IncidentResponse(BaseModel):
    id: int
    title: str
    description: str
    threat_category: str
    affected_username: Optional[str] = None
    source_ip: Optional[str] = None
    severity: str
    status: str
    confidence_score: int
    created_at: datetime

    class Config:
        from_attributes = True


class IncidentStatusUpdate(BaseModel):
    status: Literal[
        "New",
        "Investigating",
        "Resolved"
    ]
