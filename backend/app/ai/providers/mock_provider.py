"""
Mock AI provider for testing and fallback.

Implements deterministic keyword-based logic that doesn't require API keys.
Same input always produces same output.
"""

import logging
from app.ai.providers.base_provider import AIProvider
from app.models.analysis import MessageAnalysisResponse
from app.models.enums import MessageCategory, MessagePriority

logger = logging.getLogger(__name__)


class MockProvider(AIProvider):
    """Mock AI provider with deterministic keyword-based analysis.
    
    Does not call any external APIs.
    Uses keyword matching to classify messages.
    """
    
    # Keywords for each category
    CATEGORY_KEYWORDS = {
        MessageCategory.BILLING: [
            "charge", "charged", "payment", "bill", "invoice", "refund", 
            "price", "cost", "money", "subscription", "credit card", 
            "billing", "fee", "billed", "duplicate"
        ],
        MessageCategory.TECHNICAL: [
            "bug", "error", "crash", "fail", "broken", "not working",
            "issue", "problem", "slow", "performance", "glitch", "lag",
            "doesn't work", "can't use", "feature", "api"
        ],
        MessageCategory.ACCOUNT: [
            "login", "password", "account", "access", "sign in", "signin",
            "locked", "verify", "authentication", "2fa", "mfa", "session",
            "username", "email verification"
        ],
        MessageCategory.SECURITY: [
            "hack", "hacked", "breach", "security", "malicious", "suspicious",
            "unauthorized", "compromised", "stolen", "phishing", "fraud",
            "virus", "malware", "password reset"
        ],
        MessageCategory.COMPLAINT: [
            "angry", "frustrated", "disappointed", "terrible", "horrible",
            "bad experience", "unacceptable", "complain", "complaint",
            "upset", "disgusted", "worst", "never again", "unbelievable"
        ],
        MessageCategory.GENERAL: [
            "question", "how", "what", "when", "where", "help", "guide",
            "tutorial", "documentation", "faq", "learn"
        ],
    }
    
    # Priority levels based on urgency keywords
    PRIORITY_URGENT = [
        "urgent", "immediately", "asap", "emergency", "critical",
        "right now", "blocked", "can't work"
    ]
    PRIORITY_HIGH = [
        "important", "high priority", "soon", "quickly", "fast",
        "duplicate charge", "unauthorized", "stolen", "frustrated",
        "angry", "very upset", "security"
    ]
    PRIORITY_MEDIUM = [
        "problem", "issue", "bug", "slow", "error"
    ]
    
    async def analyze(self, text: str) -> MessageAnalysisResponse:
        """Analyze message using keyword-based logic.
        
        Args:
            text: Customer message text
            
        Returns:
            MessageAnalysisResponse with analysis
        """
        logger.info("MockProvider: Analyzing message with keyword-based logic")
        
        text_lower = text.lower()
        
        # Determine category by keyword matching
        category = self._determine_category(text_lower)
        
        # Determine priority
        priority = self._determine_priority(text_lower)
        
        # Generate summary (first 100 chars or full sentence)
        summary = self._generate_summary(text, category)
        
        # Generate suggested reply
        suggested_reply = self._generate_reply(category, priority)
        
        response = MessageAnalysisResponse(
            summary=summary,
            category=category,
            priority=priority,
            suggested_reply=suggested_reply
        )
        
        logger.info(f"MockProvider: Analysis complete - {category}/{priority}")
        return response
    
    def _determine_category(self, text_lower: str) -> MessageCategory:
        """Determine message category by keyword matching.
        
        Args:
            text_lower: Lowercase message text
            
        Returns:
            MessageCategory
        """
        # Count matches for each category
        scores = {}
        for category, keywords in self.CATEGORY_KEYWORDS.items():
            score = sum(1 for keyword in keywords if keyword in text_lower)
            if score > 0:
                scores[category] = score
        
        # Return category with highest score, default to GENERAL
        if scores:
            return max(scores, key=scores.get)
        return MessageCategory.GENERAL
    
    def _determine_priority(self, text_lower: str) -> MessagePriority:
        """Determine priority by keyword matching.
        
        Args:
            text_lower: Lowercase message text
            
        Returns:
            MessagePriority
        """
        # Check urgent keywords first
        if any(keyword in text_lower for keyword in self.PRIORITY_URGENT):
            return MessagePriority.URGENT
        
        # Check high priority keywords
        if any(keyword in text_lower for keyword in self.PRIORITY_HIGH):
            return MessagePriority.HIGH
        
        # Check medium priority keywords
        if any(keyword in text_lower for keyword in self.PRIORITY_MEDIUM):
            return MessagePriority.MEDIUM
        
        # Default to low
        return MessagePriority.LOW
    
    def _generate_summary(self, text: str, category: MessageCategory) -> str:
        """Generate summary of message.
        
        Args:
            text: Original message text
            category: Message category
            
        Returns:
            Summary string
        """
        # Take first 150 characters or up to first sentence
        summary = text[:150]
        if len(text) > 150:
            summary = summary.rsplit(' ', 1)[0] + "..."
        
        return summary.strip()
    
    def _generate_reply(self, category: MessageCategory, priority: MessagePriority) -> str:
        """Generate suggested reply based on category and priority.
        
        Args:
            category: Message category
            priority: Message priority
            
        Returns:
            Suggested reply string
        """
        # Base replies by category
        replies = {
            MessageCategory.BILLING: "Thank you for reporting this. We'll investigate the billing issue and get back to you shortly.",
            MessageCategory.TECHNICAL: "We're aware of this issue. Our team is working on a fix. Thank you for your patience.",
            MessageCategory.ACCOUNT: "We'll help you regain access to your account. Please check your email for verification instructions.",
            MessageCategory.SECURITY: "Your security is our top priority. We'll investigate immediately and contact you with updates.",
            MessageCategory.COMPLAINT: "We sincerely apologize for your experience. We'd like to make this right. Can we call you to discuss?",
            MessageCategory.GENERAL: "Thank you for your question. Here's some information that might help.",
            MessageCategory.OTHER: "Thank you for contacting us. We'll look into this and respond shortly.",
        }
        
        # Add urgency to reply for high priority
        reply = replies.get(category, replies[MessageCategory.GENERAL])
        
        if priority in (MessagePriority.URGENT, MessagePriority.HIGH):
            reply = "[PRIORITY] " + reply
        
        return reply
