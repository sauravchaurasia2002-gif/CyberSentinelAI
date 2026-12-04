
from pydantic import BaseModel, Field
from typing import Optional


class SecurityEventCreate(BaseModel):
    username: Optional[str] = Field(default=None, max_length=100)
    event_type: str = Field(min_length=2, max_length=100)
    source_ip: Optional[str] = Field(default=None, max_length=45)
    status: str = Field(default="New", max_length=50)
    description: Optional[str] = Field(default=None, max_length=1000)


class SecurityEventResponse(BaseModel):
    id: int
    username: Optional[str]
    event_type: str
    source_ip: Optional[str]
    status: str
    description: Optional[str]

    class Config:
        from_attributes = True


class SecurityEventAnalysisResponse(SecurityEventResponse):
    ml_analysis: Optional[dict] = None
    rule_analysis: Optional[dict] = None
    incident_created: bool = False
    incident_id: Optional[int] = None
