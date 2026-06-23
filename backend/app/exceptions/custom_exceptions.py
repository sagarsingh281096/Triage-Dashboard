"""
Custom exception classes for the application.

All business logic exceptions are defined here for centralized error handling.
"""


class ApplicationException(Exception):
    """Base exception for all application errors."""

    def __init__(self, message: str, status_code: int = 500):
        """Initialize exception.

        Args:
            message: Error message
            status_code: HTTP status code
        """
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)


class MessageNotFoundError(ApplicationException):
    """Raised when a message with given ID is not found."""

    def __init__(self, message_id: str):
        """Initialize exception.

        Args:
            message_id: ID of the message that was not found
        """
        super().__init__(f"Message not found: {message_id}", status_code=404)


class ValidationError(ApplicationException):
    """Raised when input validation fails."""

    def __init__(self, message: str):
        """Initialize exception.

        Args:
            message: Validation error message
        """
        super().__init__(f"Validation failed: {message}", status_code=400)


class InternalServerError(ApplicationException):
    """Raised for unexpected internal errors."""

    def __init__(self, message: str):
        """Initialize exception.

        Args:
            message: Error message
        """
        super().__init__(f"Internal server error: {message}", status_code=500)
