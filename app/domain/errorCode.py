class ErrorCode(str):
    """
    Enumeration of error codes used throughout the application.

    Attributes:
        BAD_REQUEST (str): Indicates a malformed or invalid request.
        NOT_FOUND (str): Indicates that the requested resource could not be found.
        TIMEOUT (str): Indicates that an operation has timed out.
        UPSTREAM_ERROR (str): Indicates an error occurred in an upstream service.
        INTERNAL_ERROR (str): Indicates an internal server error.
    """
    BAD_REQUEST = "BAD_REQUEST"
    NOT_FOUND = "NOT_FOUND"
    TIMEOUT = "TIMEOUT"
    UPSTREAM_ERROR = "UPSTREAM_ERROR"
    INTERNAL_ERROR = "INTERNAL_ERROR"