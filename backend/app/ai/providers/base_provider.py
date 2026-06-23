"""
Base AI provider interface.

Defines the contract that all AI providers must implement.
"""

import logging
from abc import ABC, abstractmethod
from app.models.analysis import MessageAnalysisResponse

logger = logging.getLogger(__name__)


class AIProvider(ABC):
    """Abstract base class for AI providers.
    
    All AI providers must implement the analyze method.
    """
    
    @abstractmethod
    async def analyze(self, text: str) -> MessageAnalysisResponse:
        """Analyze a customer message and return structured analysis.
        
        Args:
            text: Customer message text to analyze
            
        Returns:
            MessageAnalysisResponse with structured analysis
            
        Raises:
            ValueError: If analysis fails or response is invalid
        """
        pass
