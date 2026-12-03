"""FastAPI exception handlers for internal, not-found, and model failures."""

from fastapi import Request
from fastapi.responses import JSONResponse
from loguru import logger


async def internal_server_error_handler(
    request: Request,
    exc: Exception,
) -> JSONResponse:
    """Handle unexpected application exceptions.

    Args:
        request: The incoming HTTP request.
        exc: The unexpected exception raised during request processing.

    Returns:
        A generic JSON response with HTTP status code 500.
    """
    logger.critical(
        "Unhandled exception",
        method=request.method,
        path=request.url.path,
    )
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"},
        headers={"X-Request-ID": request.state.request_id},
    )


async def resource_not_found_handler(
    request: Request,
    exc: Exception,
) -> JSONResponse:
    """Handle 404 Not Found errors.

    Args:
        request: The incoming HTTP request.
        exc: The unexpected exception raised during request processing.

    Returns:
        A generic JSON response with HTTP status code 404.
    """
    return JSONResponse(
        status_code=404,
        content={"detail": str(exc)},
    )


async def model_error_handler(
    request: Request,
    exc: Exception,
) -> JSONResponse:
    """Handle 504 Bad Gateway errors.

    Args:
        request: The incoming HTTP request.
        exc: The model error exception raised during request processing.
    """
    return JSONResponse(
        status_code=504,
        content={"detail": str(exc)},
    )
