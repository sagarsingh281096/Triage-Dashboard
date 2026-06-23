"""
Repository layer for message data access.

Abstracts storage details from business logic.
Currently uses in-memory storage but can be extended to support
SQLite, PostgreSQL, or other databases.
"""

import logging
import uuid
from datetime import datetime
from typing import Optional, List

from app.models import Message, MessageStatus
from app.cache import CacheManager
from app.exceptions import MessageNotFoundError

logger = logging.getLogger(__name__)


class MessageRepository:
    """Repository for message persistence.

    Handles CRUD operations with in-memory storage and caching.
    Designed to be replaceable with database implementations.
    """

    def __init__(self, cache_manager: Optional[CacheManager] = None):
        """Initialize repository.

        Args:
            cache_manager: Optional cache manager instance. If None, caching is disabled.
        """
        self._storage: dict[str, Message] = {}
        self._cache = cache_manager
        logger.info("MessageRepository initialized")

    def create(self, message: Message) -> Message:
        """Create and store a new message.

        Args:
            message: Message object to store

        Returns:
            The created message

        Raises:
            ValueError: If message ID already exists
        """
        if message.id in self._storage:
            logger.warning(f"Attempt to create message with duplicate ID: {message.id}")
            raise ValueError(f"Message with ID {message.id} already exists")

        self._storage[message.id] = message
        logger.info(f"Message created: {message.id}")

        # Invalidate cache
        self._invalidate_list_cache()

        return message

    def get_by_id(self, message_id: str) -> Message:
        """Get message by ID.

        Args:
            message_id: Message ID

        Returns:
            Message object

        Raises:
            MessageNotFoundError: If message not found
        """
        # Check cache first
        if self._cache:
            cached = self._cache.get(f"message_{message_id}")
            if cached:
                return cached

        if message_id not in self._storage:
            logger.warning(f"Message not found: {message_id}")
            raise MessageNotFoundError(message_id)

        message = self._storage[message_id]

        # Cache the result
        if self._cache:
            self._cache.set(f"message_{message_id}", message)

        return message

    def get_all(self, status: Optional[MessageStatus] = None) -> List[Message]:
        """Get all messages, optionally filtered by status.

        Args:
            status: Optional status filter

        Returns:
            List of Message objects
        """
        # Check cache first
        cache_key = f"all_messages_{status.value if status else 'all'}"
        if self._cache:
            cached = self._cache.get(cache_key)
            if cached:
                return cached

        messages = list(self._storage.values())

        # Filter by status if provided
        if status:
            messages = [m for m in messages if m.status == status]

        # Sort by created_at descending (newest first)
        messages.sort(key=lambda m: m.created_at, reverse=True)

        # Cache the result
        if self._cache:
            self._cache.set(cache_key, messages)

        logger.debug(f"Retrieved {len(messages)} messages (status={status})")
        return messages

    def update(self, message_id: str, updated_message: Message) -> Message:
        """Update an existing message.

        Args:
            message_id: Message ID to update
            updated_message: Updated message object

        Returns:
            Updated message

        Raises:
            MessageNotFoundError: If message not found
        """
        if message_id not in self._storage:
            logger.warning(f"Attempt to update non-existent message: {message_id}")
            raise MessageNotFoundError(message_id)

        updated_message.updated_at = datetime.utcnow()
        self._storage[message_id] = updated_message
        logger.info(f"Message updated: {message_id}")

        # Invalidate cache
        self._invalidate_message_cache(message_id)
        self._invalidate_list_cache()

        return updated_message

    def delete(self, message_id: str) -> None:
        """Delete a message.

        Args:
            message_id: Message ID to delete

        Raises:
            MessageNotFoundError: If message not found
        """
        if message_id not in self._storage:
            logger.warning(f"Attempt to delete non-existent message: {message_id}")
            raise MessageNotFoundError(message_id)

        del self._storage[message_id]
        logger.info(f"Message deleted: {message_id}")

        # Invalidate cache
        self._invalidate_message_cache(message_id)
        self._invalidate_list_cache()

    def exists(self, message_id: str) -> bool:
        """Check if a message exists.

        Args:
            message_id: Message ID

        Returns:
            True if message exists, False otherwise
        """
        return message_id in self._storage

    def count(self) -> int:
        """Get total count of messages.

        Returns:
            Total number of messages
        """
        return len(self._storage)

    def _invalidate_message_cache(self, message_id: str) -> None:
        """Invalidate cache for a specific message.

        Args:
            message_id: Message ID
        """
        if self._cache:
            self._cache.delete(f"message_{message_id}")
            logger.debug(f"Invalidated cache for message: {message_id}")

    def _invalidate_list_cache(self) -> None:
        """Invalidate cache for all message lists."""
        if self._cache:
            for status in MessageStatus:
                self._cache.delete(f"all_messages_{status.value}")
            self._cache.delete("all_messages_all")
            logger.debug("Invalidated list cache")
