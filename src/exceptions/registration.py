"""Registers application-wide exception handlers on the FastAPI app."""

from fastapi import FastAPI

from src.exceptions.errors import ModelError, NotFoundError
from src.exceptions.handlers import internal_server_error_handler, model_error_handler, resource_not_found_handler


def register_exception_handlers(app: FastAPI) -> None:
    """Register application exception handlers with FastAPI.

    Args:
        app: The FastAPI application instance to configure.
    """
    app.add_exception_handler(
        Exception,
        internal_server_error_handler,
    )

    app.add_exception_handler(
        NotFoundError,
        resource_not_found_handler,
    )

    app.add_exception_handler(
        ModelError,
        model_error_handler,
    )
