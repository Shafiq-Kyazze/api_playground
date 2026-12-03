"""Dependency helpers that expose the shared redaction model to routes."""

from typing import Annotated

from fastapi import Depends, Request

from src.model import RedactionModel


def get_model(request: Request) -> RedactionModel:
    """Return the shared redaction model loaded at app startup.

    Args:
        request: The incoming request, used to reach `app.state`.

    Returns:
        The `RedactionModel` instance created in the lifespan handler.
    """
    return request.app.state.model


ModelDep = Annotated[RedactionModel, Depends(get_model)]
