"""
AI Analysis Service.

Orchestrates AI analysis with caching and error handling.
Integrates provider abstraction with cache layer.
"""

import logging
from typing import Optional

from app.models.analysis import MessageAnalysisResponse
from app.ai.ai_factory import AIFactory
from app.cache import CacheManager
from app.exceptions import ValidationError

logger = logging.getLogger(__name__)


class AIAnalysisService:
    """Service layer for AI message analysis.
    
    Handles:
    - AI provider orchestration
    - Caching of analysis results
    - Error handling and fallback
    - Prompt injection protection
    """
    
    def __init__(self, cache_manager: Optional[CacheManager] = None):
        """Initialize AI analysis service.
        
        Args:
            cache_manager: CacheManager instance for caching results (optional)
        """
        self.cache_manager = cache_manager
        self.provider = AIFactory.get_provider()
        logger.info("AIAnalysisService initialized")
    
    async def analyze_message(
        self,
        message_id: str,
        message_text: str,
        use_cache: bool = True
    ) -> MessageAnalysisResponse:
        """Analyze a customer message.
        
        Checks cache first, then calls AI provider if needed.
        
        Args:
            message_id: ID of the message (used for caching)
            message_text: Customer message text
            use_cache: Whether to use cached results (default: True)
            
        Returns:
            MessageAnalysisResponse with analysis
            
        Raises:
            ValidationError: If analysis fails
        """
        cache_key = f"analysis:{message_id}"
        
        # Check cache
        if use_cache and self.cache_manager:
            cached = self.cache_manager.get(cache_key)
            if cached:
                logger.info(f"Analysis cache hit for message {message_id}")
                return cached
        
        # Call AI provider
        try:
            logger.info(f"Analyzing message {message_id}")
            analysis = await self.provider.analyze(message_text)
            
            # Cache result
            if self.cache_manager:
                self.cache_manager.set(cache_key, analysis)
                logger.info(f"Cached analysis for message {message_id}")
            
            return analysis
            
        except ValueError as e:
            logger.error(f"Analysis failed for message {message_id}: {e}")
            raise ValidationError(str(e))
        except Exception as e:
            logger.error(f"Unexpected error analyzing message {message_id}: {e}")
            raise ValidationError(f"Failed to analyze message: {str(e)}")
    
    def invalidate_cache(self, message_id: str) -> None:
        """Invalidate cached analysis for a message.
        
        Call this when message content changes.
        
        Args:
            message_id: ID of the message
        """
        if self.cache_manager:
            cache_key = f"analysis:{message_id}"
            self.cache_manager.delete(cache_key)
            logger.info(f"Invalidated analysis cache for message {message_id}")
