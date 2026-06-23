"""
Router for message endpoints.

Defines all HTTP endpoints for message operations.
"""

import logging
from typing import Optional, List

from fastapi import APIRouter, HTTPException, Query

from app.models import (
    CreateMessageRequest,
    UpdateMessageRequest,
    MessageResponse,
    MessageAnalysisResponse,
)
from app.services import MessageService, AIAnalysisService
from app.exceptions import ApplicationException

logger = logging.getLogger(__name__)

# Will be configured in main.py
router = APIRouter(prefix="/messages", tags=["messages"])
service: Optional[MessageService] = None
ai_service: Optional[AIAnalysisService] = None


def set_service(message_service: MessageService) -> None:
    """Set the message service instance.

    Args:
        message_service: MessageService instance
    """
    global service
    service = message_service


def set_ai_service(analysis_service: AIAnalysisService) -> None:
    """Set the AI analysis service instance.

    Args:
        analysis_service: AIAnalysisService instance
    """
    global ai_service
    ai_service = analysis_service


@router.post("", response_model=MessageResponse, status_code=201)
async def create_message(request: CreateMessageRequest) -> MessageResponse:
    """Create a new customer support message.

    Args:
        request: Message creation request

    Returns:
        Created message

    Raises:
        HTTPException: If validation fails
    """
    try:
        message = service.create_message(request)
        return MessageResponse(**message.model_dump())
    except ApplicationException as e:
        logger.error(f"Error creating message: {e.message}")
        raise HTTPException(status_code=e.status_code, detail=e.message)
    except Exception as e:
        logger.error(f"Unexpected error creating message: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")


@router.get("", response_model=List[MessageResponse])
async def get_all_messages(
    status: Optional[str] = Query(None, description="Filter by status: pending or reviewed")
) -> List[MessageResponse]:
    """Get all messages, optionally filtered by status.

    Args:
        status: Optional status filter ('pending' or 'reviewed')

    Returns:
        List of messages

    Raises:
        HTTPException: If invalid status
    """
    try:
        messages = service.get_all_messages(status=status)
        return [MessageResponse(**m.model_dump()) for m in messages]
    except ApplicationException as e:
        logger.error(f"Error fetching messages: {e.message}")
        raise HTTPException(status_code=e.status_code, detail=e.message)
    except Exception as e:
        logger.error(f"Unexpected error fetching messages: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")


@router.get("/{message_id}", response_model=MessageResponse)
async def get_message(message_id: str) -> MessageResponse:
    """Get a single message by ID.

    Args:
        message_id: Message ID

    Returns:
        Message

    Raises:
        HTTPException: If message not found
    """
    try:
        message = service.get_message(message_id)
        return MessageResponse(**message.model_dump())
    except ApplicationException as e:
        logger.error(f"Error fetching message {message_id}: {e.message}")
        raise HTTPException(status_code=e.status_code, detail=e.message)
    except Exception as e:
        logger.error(f"Unexpected error fetching message {message_id}: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")


@router.put("/{message_id}", response_model=MessageResponse)
async def update_message(
    message_id: str, request: UpdateMessageRequest
) -> MessageResponse:
    """Update a message.

    Args:
        message_id: Message ID
        request: Update request with fields to update

    Returns:
        Updated message

    Raises:
        HTTPException: If message not found or validation fails
    """
    try:
        message = service.update_message(message_id, request)
        return MessageResponse(**message.model_dump())
    except ApplicationException as e:
        logger.error(f"Error updating message {message_id}: {e.message}")
        raise HTTPException(status_code=e.status_code, detail=e.message)
    except Exception as e:
        logger.error(f"Unexpected error updating message {message_id}: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")


@router.delete("/{message_id}", status_code=204)
async def delete_message(message_id: str) -> None:
    """Delete a message.

    Args:
        message_id: Message ID

    Raises:
        HTTPException: If message not found
    """
    try:
        service.delete_message(message_id)
    except ApplicationException as e:
        logger.error(f"Error deleting message {message_id}: {e.message}")
        raise HTTPException(status_code=e.status_code, detail=e.message)
    except Exception as e:
        logger.error(f"Unexpected error deleting message {message_id}: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")


@router.post("/{message_id}/review", response_model=MessageResponse)
async def mark_message_as_reviewed(message_id: str) -> MessageResponse:
    """Mark a message as reviewed.

    Args:
        message_id: Message ID

    Returns:
        Updated message with reviewed status

    Raises:
        HTTPException: If message not found
    """
    try:
        message = service.mark_as_reviewed(message_id)
        return MessageResponse(**message.model_dump())
    except ApplicationException as e:
        logger.error(f"Error marking message {message_id} as reviewed: {e.message}")
        raise HTTPException(status_code=e.status_code, detail=e.message)
    except Exception as e:
        logger.error(f"Unexpected error marking message {message_id} as reviewed: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")


@router.post("/{message_id}/analyze", response_model=MessageAnalysisResponse)
async def analyze_message(message_id: str) -> MessageAnalysisResponse:
    """Analyze a message with AI to get summary, category, priority, and suggested reply.

    Args:
        message_id: Message ID

    Returns:
        MessageAnalysisResponse with AI analysis

    Raises:
        HTTPException: If message not found or analysis fails
    """
    try:
        # Get the message
        message = service.get_message(message_id)
        
        # Analyze with AI
        analysis = await ai_service.analyze_message(
            message_id=message_id,
            message_text=message.text
        )
        
        return analysis
    except ApplicationException as e:
        logger.error(f"Error analyzing message {message_id}: {e.message}")
        raise HTTPException(status_code=e.status_code, detail=e.message)
    except Exception as e:
        logger.error(f"Unexpected error analyzing message {message_id}: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")
