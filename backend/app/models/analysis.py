"""
Pydantic models for AI analysis domain.

Defines request/response schemas for AI analysis operations.
"""

from pydantic import BaseModel, Field
from app.models.enums import MessageCategory, MessagePriority


class MessageAnalysisResponse(BaseModel):
    """AI analysis result for a message.
    
    Contains structured analysis output from AI providers.
    """
    
    summary: str = Field(
        ..., 
        min_length=1, 
        max_length=500,
        description="Short summary of the customer issue"
    )
    category: MessageCategory = Field(
        ...,
        description="Category of the message"
    )
    priority: MessagePriority = Field(
        ...,
        description="Priority level of the message"
    )
    suggested_reply: str = Field(
        ...,
        min_length=1,
        max_length=1000,
        description="Suggested response to the customer"
    )
    
    class Config:
        """Pydantic config."""
        json_schema_extra = {
            "example": {
                "summary": "Customer reports duplicate charge.",
                "category": "billing",
                "priority": "high",
                "suggested_reply": "We are investigating the duplicate charge."
            }
        }
