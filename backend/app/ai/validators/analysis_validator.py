"""
Analysis response validator.

Validates AI provider responses against expected schema and enums.
Rejects invalid responses before they reach the frontend.
"""

import logging
from typing import Dict, Any

from pydantic import ValidationError

from app.models.analysis import MessageAnalysisResponse
from app.models.enums import MessageCategory, MessagePriority

logger = logging.getLogger(__name__)


def validate_analysis(data: Dict[str, Any]) -> MessageAnalysisResponse:
    """Validate AI analysis response.
    
    Ensures response matches schema and contains valid enum values.
    Never trusts raw LLM output.
    
    Args:
        data: Dictionary from AI provider (usually JSON parsed)
        
    Returns:
        Validated MessageAnalysisResponse
        
    Raises:
        ValueError: If validation fails
    """
    try:
        # Normalize field names (snake_case from API vs camelCase from some AI)
        normalized_data = {
            "summary": data.get("summary"),
            "category": data.get("category"),
            "priority": data.get("priority"),
            "suggested_reply": data.get("suggested_reply") or data.get("suggestedReply"),
        }
        
        # Pydantic validation with enum checking
        response = MessageAnalysisResponse(**normalized_data)
        
        logger.info(f"Analysis validation passed: {response.category}/{response.priority}")
        return response
        
    except ValidationError as e:
        logger.error(f"Analysis validation failed: {e}")
        raise ValueError(f"Invalid analysis response: {e.errors()}")
    except KeyError as e:
        logger.error(f"Missing required field in analysis: {e}")
        raise ValueError(f"Missing required field: {e}")
    except Exception as e:
        logger.error(f"Unexpected error validating analysis: {e}")
        raise ValueError(f"Failed to validate analysis: {str(e)}")
