"""
OpenAI AI provider.

Integrates with OpenAI API for message analysis.
Handles API calls, timeouts, and error handling.
"""

import json
import logging
import asyncio
from typing import Optional

from app.ai.providers.base_provider import AIProvider
from app.models.analysis import MessageAnalysisResponse
from app.config import settings

logger = logging.getLogger(__name__)


class OpenAIProvider(AIProvider):
    """OpenAI API provider for message analysis.
    
    Requires OPENAI_API_KEY environment variable.
    Configurable model and timeout.
    """
    
    def __init__(
        self,
        api_key: Optional[str] = None,
        model: str = "gpt-3.5-turbo",
        timeout: int = 10
    ):
        """Initialize OpenAI provider.
        
        Args:
            api_key: OpenAI API key (defaults to settings.OPENAI_API_KEY)
            model: Model name (defaults to gpt-3.5-turbo)
            timeout: Request timeout in seconds (defaults to 10)
            
        Raises:
            ValueError: If API key is not provided or empty
        """
        self.api_key = api_key or settings.OPENAI_API_KEY
        if not self.api_key:
            raise ValueError("OPENAI_API_KEY not provided")
        
        self.model = model
        self.timeout = timeout
        
        logger.info(f"OpenAIProvider initialized: model={model}, timeout={timeout}s")
    
    async def analyze(self, text: str) -> MessageAnalysisResponse:
        """Analyze message using OpenAI API.
        
        Args:
            text: Customer message text to analyze
            
        Returns:
            MessageAnalysisResponse with AI analysis
            
        Raises:
            ValueError: If API call fails or response is invalid
        """
        try:
            # Import here to avoid hard dependency
            import openai
        except ImportError:
            raise ValueError(
                "openai package not installed. Install with: pip install openai"
            )
        
        logger.info("OpenAIProvider: Calling OpenAI API")
        
        # Set API key
        openai.api_key = self.api_key
        
        # Build prompt
        from app.ai.prompts.support_analysis_prompt import get_system_prompt, get_user_prompt
        
        system_prompt = get_system_prompt()
        user_prompt = get_user_prompt(text)
        
        try:
            # Make API call with timeout
            response = await asyncio.wait_for(
                asyncio.to_thread(
                    openai.ChatCompletion.create,
                    model=self.model,
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt}
                    ],
                    temperature=0,
                    response_format={"type": "json_object"}
                ),
                timeout=self.timeout
            )
            
            # Parse response
            content = response.choices[0].message.content
            analysis_dict = json.loads(content)
            
            # Validate and return
            from app.ai.validators.analysis_validator import validate_analysis
            return validate_analysis(analysis_dict)
            
        except asyncio.TimeoutError:
            logger.error("OpenAI API request timed out")
            raise ValueError(f"OpenAI API timeout after {self.timeout}s")
        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse OpenAI response: {e}")
            raise ValueError("OpenAI returned invalid JSON")
        except Exception as e:
            logger.error(f"OpenAI API error: {str(e)}")
            raise ValueError(f"OpenAI API error: {str(e)}")
