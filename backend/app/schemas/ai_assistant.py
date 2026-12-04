
from pydantic import BaseModel, Field


class SecurityAssistantRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=3,
        max_length=2000,
        description="Question asked by the security analyst"
    )


class SecurityAssistantResponse(BaseModel):
    answer: str
