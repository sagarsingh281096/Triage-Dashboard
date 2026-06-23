"""
AI provider factory.

Centralized factory for creating AI providers based on configuration.
Handles provider selection, initialization, and fallback logic.
"""

import logging
from typing import Optional

from app.config import settings
from app.ai.providers.base_provider import AIProvider
from app.ai.providers.mock_provider import MockProvider
from app.ai.providers.openai_provider import OpenAIProvider

logger = logging.getLogger(__name__)


class AIFactory:
    """Factory for creating AI providers.
    
    Selects provider based on AI_MODE setting.
    Supports fallback to mock mode if real providers fail.
    """
    
    _instance: Optional[AIProvider] = None
    _mode: str = ""
    
    @classmethod
    def create_provider(cls, mode: Optional[str] = None) -> AIProvider:
        """Create AI provider based on mode.
        
        Args:
            mode: AI mode ('mock', 'openai'). Defaults to settings.AI_MODE
            
        Returns:
            AIProvider instance
            
        Raises:
            ValueError: If mode is invalid or provider cannot be initialized
        """
        mode = mode or settings.AI_MODE
        mode = mode.lower().strip()
        
        logger.info(f"Creating AI provider with mode: {mode}")
        
        if mode == "mock":
            return MockProvider()
        
        elif mode == "openai":
            try:
                return OpenAIProvider(
                    api_key=settings.OPENAI_API_KEY,
                    timeout=settings.AI_TIMEOUT_SECONDS
                )
            except ValueError as e:
                logger.error(f"Failed to initialize OpenAI provider: {e}")
                logger.warning("Falling back to mock provider")
                return MockProvider()
        
        else:
            logger.error(f"Unknown AI mode: {mode}")
            raise ValueError(f"Unknown AI mode: {mode}. Use 'mock' or 'openai'")
    
    @classmethod
    def get_provider(cls) -> AIProvider:
        """Get or create singleton AI provider instance.
        
        Returns:
            AIProvider instance
        """
        mode = settings.AI_MODE.lower().strip()
        
        # Reinitialize if mode changed
        if cls._instance is None or cls._mode != mode:
            cls._instance = cls.create_provider(mode)
            cls._mode = mode
        
        return cls._instance
