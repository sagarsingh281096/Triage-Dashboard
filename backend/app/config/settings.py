"""
Application configuration from environment variables.

All configuration should come from environment, not hardcoded.
"""

import os
import logging
from typing import Optional


class Settings:
    """Application settings loaded from environment variables."""

    # Application
    APP_NAME: str = os.getenv("APP_NAME", "Support Triage Dashboard")
    APP_VERSION: str = os.getenv("APP_VERSION", "1.0.0")
    DEBUG: bool = os.getenv("DEBUG", "false").lower() == "true"

    # Server
    HOST: str = os.getenv("HOST", "0.0.0.0")
    PORT: int = int(os.getenv("PORT", "8000"))

    # Cache
    CACHE_MAX_SIZE: int = int(os.getenv("CACHE_MAX_SIZE", "1000"))
    CACHE_TTL_SECONDS: int = int(os.getenv("CACHE_TTL_SECONDS", "300"))

    # Logging
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")

    # AI Configuration (for future use)
    AI_MODE: str = os.getenv("AI_MODE", "mock")  # 'mock', 'openai', 'anthropic'
    OPENAI_API_KEY: Optional[str] = os.getenv("OPENAI_API_KEY")
    ANTHROPIC_API_KEY: Optional[str] = os.getenv("ANTHROPIC_API_KEY")
    AI_TIMEOUT_SECONDS: int = int(os.getenv("AI_TIMEOUT_SECONDS", "10"))

    @classmethod
    def log_config(cls) -> None:
        """Log configuration (without exposing secrets)."""
        logger = logging.getLogger(__name__)
        logger.info(f"APP_NAME={cls.APP_NAME}")
        logger.info(f"APP_VERSION={cls.APP_VERSION}")
        logger.info(f"DEBUG={cls.DEBUG}")
        logger.info(f"HOST={cls.HOST}")
        logger.info(f"PORT={cls.PORT}")
        logger.info(f"CACHE_MAX_SIZE={cls.CACHE_MAX_SIZE}")
        logger.info(f"CACHE_TTL_SECONDS={cls.CACHE_TTL_SECONDS}")
        logger.info(f"LOG_LEVEL={cls.LOG_LEVEL}")
        logger.info(f"AI_MODE={cls.AI_MODE}")
        logger.info("(API keys are not logged)")


# Global settings instance
settings = Settings()
