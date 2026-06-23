"""
Enums for domain models.

Defines all enumeration types used in the message domain.
"""

from enum import Enum


class MessageStatus(str, Enum):
    """Status of a message in the support triage system."""

    PENDING = "pending"
    REVIEWED = "reviewed"


class MessageCategory(str, Enum):
    """Category of customer support message."""

    BILLING = "billing"
    TECHNICAL = "technical"
    ACCOUNT = "account"
    COMPLAINT = "complaint"
    SECURITY = "security"
    GENERAL = "general"
    OTHER = "other"


class MessagePriority(str, Enum):
    """Priority level of a message."""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"
