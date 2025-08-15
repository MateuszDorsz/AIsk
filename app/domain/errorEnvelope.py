from pydantic import BaseModel

from app.domain import errorDetails


class ErrorEnvelope(BaseModel):
    """
    Represents a standardized error response envelope.

    Attributes:
        error (errorDetails): Detailed information about the error that occurred.
    """
    error: errorDetails