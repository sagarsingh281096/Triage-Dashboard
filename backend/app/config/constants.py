"""
Application constants.

Define all constant values here.
"""

# Message constraints
MESSAGE_ID_PREFIX = "msg_"
MAX_CUSTOMER_NAME_LENGTH = 255
MAX_EMAIL_LENGTH = 255
MIN_MESSAGE_TEXT_LENGTH = 1

# API Response messages
MSG_SUCCESS = "Success"
MSG_NOT_FOUND = "Not found"
MSG_VALIDATION_ERROR = "Validation error"
MSG_INTERNAL_ERROR = "Internal server error"

# Cache keys
CACHE_PREFIX_MESSAGE = "message_"
CACHE_PREFIX_ALL_MESSAGES = "all_messages_"

# Logging
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
