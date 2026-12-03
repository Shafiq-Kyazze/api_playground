"""HTTP middleware for request IDs and request timing logs."""

import time
import uuid

from loguru import logger
from starlette.datastructures import Headers, MutableHeaders
from starlette.types import ASGIApp, Message, Receive, Scope, Send


class RequestMiddleware:
    """Add request IDs and request timing to HTTP responses."""

    def __init__(self, app: ASGIApp) -> None:
        """Initialize the request middleware.

        Args:
            app: The ASGI application to wrap with the middleware.
        """
        self.app = app

    async def __call__(
        self,
        scope: Scope,
        receive: Receive,
        send: Send,
    ) -> None:
        """Process an incoming ASGI request.
        For HTTP requests, assigns or propagates a request ID, stores it in the
        request state, adds it to the response headers and logging context, and
        records request timing and response metadata.

        Non-HTTP requests are passed directly to the wrapped application.

        Args:
            scope: The ASGI connection scope containing request metadata.
            receive: The ASGI callable used to receive incoming messages.
            send: The ASGI callable used to send outgoing messages.
        """
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return

        request_id = Headers(scope=scope).get("x-request-id") or str(uuid.uuid4())

        scope.setdefault("state", {})["request_id"] = request_id
        start = time.perf_counter()

        async def send_wrapper(message: Message) -> None:
            """Add request metadata to the response and log completion.

            Args:
                message: The ASGI message being sent to the client.
            """
            if message["type"] == "http.response.start":
                MutableHeaders(scope=message)["x-request-id"] = request_id

                logger.bind(
                    method=scope["method"],
                    path=scope["path"],
                    status_code=message["status"],
                    process_time_ms=round(
                        (time.perf_counter() - start) * 1000,
                        2,
                    ),
                ).info("Request completed")

            await send(message)

        with logger.contextualize(request_id=request_id):
            await self.app(scope, receive, send_wrapper)
