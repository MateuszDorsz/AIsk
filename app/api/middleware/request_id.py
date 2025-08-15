import uuid
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.types import ASGIApp
from typing import Callable


class RequestIdMiddleware(BaseHTTPMiddleware):
    """
    ASGI middleware that ensures every request has a unique request ID.

    This middleware checks for an incoming request ID in the specified header (default: "x-request-id").
    If not present, it generates a new UUID as the request ID. The request ID is attached to both
    the request state (accessible as `request.state.request_id`) and the response headers, allowing
    for easy tracing of requests throughout the application.

    Args:
        app (ASGIApp): The ASGI application instance.
        header_name (str, optional): The name of the header to use for the request ID. Defaults to "x-request-id".

    Attributes:
        header_name (str): The header name used for the request ID.

    Methods:
        dispatch(request: Request, call_next: Callable):
            Processes the incoming request, attaches a request ID, and ensures it is present in the response.
    """
    def __init__(self, app: ASGIApp, header_name: str = "x-request-id"):
        super().__init__(app)
        self.header_name = header_name

    async def dispatch(self, request: Request, call_next: Callable):
        incoming_id = request.headers.get(self.header_name)
        request_id = incoming_id or str(uuid.uuid4())

        request.state.request_id = request_id

        response = await call_next(request)
        response.headers[self.header_name] = request_id
        return response
