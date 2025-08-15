from typing import Optional, Any
from pydantic import BaseModel


class ErrorDetails(BaseModel):
    """
    Represents detailed information about an error that occurred during a request.

    Attributes:
        code (str): A machine-readable error code identifying the type of error.
        message (str): A human-readable description of the error.
        request_id (str): The unique identifier of the request associated with the error.
        context (Optional[dict[str, Any]]): Additional context or metadata related to the error, if available.
    """
    code: str
    message: str
    request_id: str
    context: Optional[dict[str, Any]] = None