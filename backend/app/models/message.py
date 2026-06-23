"""
Pydantic models for message domain.

Defines request/response schemas with validation.
"""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, field_validator

from app.models.enums import MessageStatus, MessageCategory, MessagePriority


class MessageBase(BaseModel):
    """Base fields for message models."""

    customer_name: str = Field(..., min_length=1, max_length=255, description="Name of the customer")
    email: str = Field(..., min_length=5, max_length=255, description="Email address of the customer")
    text: str = Field(..., min_length=1, description="Customer support message text")

    @field_validator("email")
    @classmethod
    def validate_email(cls, v: str) -> str:
        """Basic email validation."""
        if "@" not in v or "." not in v.split("@")[1]:
            raise ValueError("Invalid email format")
        return v

    @field_validator("text")
    @classmethod
    def validate_text(cls, v: str) -> str:
        """Ensure text is not empty after stripping."""
        if not v.strip():
            raise ValueError("Message text cannot be empty")
        return v.strip()


class CreateMessageRequest(MessageBase):
    """Request model for creating a new message."""

    pass


class UpdateMessageRequest(BaseModel):
    """Request model for updating a message."""

    customer_name: Optional[str] = Field(None, min_length=1, max_length=255)
    email: Optional[str] = Field(None, min_length=5, max_length=255)
    text: Optional[str] = Field(None, min_length=1)
    status: Optional[MessageStatus] = None

    @field_validator("email")
    @classmethod
    def validate_email(cls, v: Optional[str]) -> Optional[str]:
        """Basic email validation."""
        if v is not None and ("@" not in v or "." not in v.split("@")[1]):
            raise ValueError("Invalid email format")
        return v


class Message(MessageBase):
    """Internal message model representing stored data."""

    id: str = Field(..., description="Unique message identifier")
    status: MessageStatus = Field(default=MessageStatus.PENDING, description="Current status of the message")
    created_at: datetime = Field(..., description="Timestamp when message was created")
    updated_at: datetime = Field(..., description="Timestamp when message was last updated")

    class Config:
        """Pydantic config."""
        from_attributes = True


class MessageResponse(Message):
    """Response model for API responses."""

    class Config:
        """Pydantic config."""
        from_attributes = True
        json_schema_extra = {
            "example": {
                "id": "msg_001",
                "customer_name": "Rahul Sharma",
                "email": "rahul@example.com",
                "text": "I was charged twice this month and nobody is responding. Please refund immediately.",
                "status": "pending",
                "created_at": "2026-06-20T10:30:00Z",
                "updated_at": "2026-06-20T10:30:00Z",
            }
        }
