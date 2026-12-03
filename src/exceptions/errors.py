"""Custom application exceptions used for expected API error states."""

from typing import Any


class AppError(Exception):
    """Base exception for expected application errors.

    Attributes:
        status_code: HTTP status code returned to the client.
        code: Machine-readable error code.
        default_message: Default human-readable error message.
    """

    status_code: int = 500
    code: str = "internal_error"
    message: str = "Something went wrong"

    def __init__(self, message: str | None = None, **details: Any):
        """Initialize an application error.

        Args:
            message: Optional custom error message. If omitted, the
                exception's default message is used.
            **details: Additional contextual information about the error.
        """
        self.message = message or self.message
        self.details = details or None
        super().__init__(self.message)


class NotFoundError(AppError):
    """Raised when a requested resource cannot be found."""

    status_code = 404
    code = "not_found"
    default_message = "Resource not found"


class ModelError(AppError):
    """Raised when an ML model operation fails."""

    status_code = 504
    code = "model_error"
    default_message = "Model couldn't redact text"
