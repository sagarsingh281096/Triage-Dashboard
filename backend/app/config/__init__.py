"""Config package."""

from app.config.settings import Settings, settings
from app.config.constants import (
    MESSAGE_ID_PREFIX,
    MAX_CUSTOMER_NAME_LENGTH,
    MAX_EMAIL_LENGTH,
    MIN_MESSAGE_TEXT_LENGTH,
)

__all__ = [
    "Settings",
    "settings",
    "MESSAGE_ID_PREFIX",
    "MAX_CUSTOMER_NAME_LENGTH",
    "MAX_EMAIL_LENGTH",
    "MIN_MESSAGE_TEXT_LENGTH",
]
