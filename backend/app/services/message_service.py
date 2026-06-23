"""
Service layer for message business logic.

Orchestrates repository and validation operations.
Contains all business rules and logic.
"""

import logging
import uuid
from datetime import datetime
from typing import Optional, List

from app.models import (
    Message,
    CreateMessageRequest,
    UpdateMessageRequest,
    MessageStatus,
)
from app.repositories import MessageRepository
from app.exceptions import ValidationError, MessageNotFoundError

logger = logging.getLogger(__name__)


class MessageService:
    """Service layer for message operations.

    Handles:
    - Business logic and validation
    - Coordination with repository
    - Error handling
    - Message lifecycle management
    """

    def __init__(self, repository: MessageRepository):
        """Initialize message service.

        Args:
            repository: MessageRepository instance for data access
        """
        self.repository = repository
        logger.info("MessageService initialized")

    def create_message(self, request: CreateMessageRequest) -> Message:
        """Create a new message.

        Args:
            request: CreateMessageRequest with message details

        Returns:
            Created Message object

        Raises:
            ValidationError: If validation fails
        """
        logger.info(f"Creating message from {request.email}")

        # Validate request (Pydantic already did this, but extra checks can go here)
        if not request.customer_name.strip():
            raise ValidationError("Customer name cannot be empty")

        if not request.text.strip():
            raise ValidationError("Message text cannot be empty")

        # Create message entity
        message = Message(
            id=f"msg_{uuid.uuid4().hex[:12].upper()}",
            customer_name=request.customer_name,
            email=request.email,
            text=request.text,
            status=MessageStatus.PENDING,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow(),
        )

        # Persist
        created = self.repository.create(message)
        logger.info(f"Message created: {created.id}")

        return created

    def get_message(self, message_id: str) -> Message:
        """Get message by ID.

        Args:
            message_id: Message ID

        Returns:
            Message object

        Raises:
            MessageNotFoundError: If message not found
        """
        logger.debug(f"Fetching message: {message_id}")
        return self.repository.get_by_id(message_id)

    def get_all_messages(self, status: Optional[str] = None) -> List[Message]:
        """Get all messages, optionally filtered by status.

        Args:
            status: Optional status filter ('pending' or 'reviewed')

        Returns:
            List of Message objects

        Raises:
            ValidationError: If invalid status
        """
        message_status = None

        if status:
            try:
                message_status = MessageStatus(status)
            except ValueError:
                valid_statuses = [s.value for s in MessageStatus]
                raise ValidationError(
                    f"Invalid status '{status}'. Must be one of: {', '.join(valid_statuses)}"
                )

        logger.debug(f"Fetching all messages (status={status})")
        return self.repository.get_all(status=message_status)

    def update_message(
        self, message_id: str, request: UpdateMessageRequest
    ) -> Message:
        """Update a message.

        Args:
            message_id: Message ID to update
            request: UpdateMessageRequest with fields to update

        Returns:
            Updated Message object

        Raises:
            MessageNotFoundError: If message not found
            ValidationError: If validation fails
        """
        logger.info(f"Updating message: {message_id}")

        # Get existing message
        existing = self.repository.get_by_id(message_id)

        # Update only provided fields
        if request.customer_name is not None:
            existing.customer_name = request.customer_name

        if request.email is not None:
            existing.email = request.email

        if request.text is not None:
            existing.text = request.text

        if request.status is not None:
            existing.status = request.status

        # Update timestamp
        existing.updated_at = datetime.utcnow()

        # Persist
        updated = self.repository.update(message_id, existing)
        logger.info(f"Message updated: {message_id}")

        return updated

    def mark_as_reviewed(self, message_id: str) -> Message:
        """Mark a message as reviewed.

        Args:
            message_id: Message ID to mark as reviewed

        Returns:
            Updated Message object

        Raises:
            MessageNotFoundError: If message not found
        """
        logger.info(f"Marking message as reviewed: {message_id}")

        existing = self.repository.get_by_id(message_id)
        existing.status = MessageStatus.REVIEWED
        existing.updated_at = datetime.utcnow()

        updated = self.repository.update(message_id, existing)
        logger.info(f"Message marked as reviewed: {message_id}")

        return updated

    def delete_message(self, message_id: str) -> None:
        """Delete a message.

        Args:
            message_id: Message ID to delete

        Raises:
            MessageNotFoundError: If message not found
        """
        logger.info(f"Deleting message: {message_id}")
        self.repository.delete(message_id)
        logger.info(f"Message deleted: {message_id}")

    def get_stats(self) -> dict:
        """Get message statistics.

        Returns:
            Dictionary with stats
        """
        all_messages = self.repository.get_all()
        pending = len([m for m in all_messages if m.status == MessageStatus.PENDING])
        reviewed = len([m for m in all_messages if m.status == MessageStatus.REVIEWED])

        return {
            "total_messages": len(all_messages),
            "pending": pending,
            "reviewed": reviewed,
        }
