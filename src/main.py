"""Application entrypoint for the text redaction FastAPI service."""

from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI

from src.exceptions.registration import register_exception_handlers
from src.middleware.requests import RequestMiddleware
from src.model import RedactionModel
from src.routers import redaction, testing


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Initialize the model and store it in the app state.

    Parameters
    ----------
    app : FastAPI
        A FastAPI application instance.
    """
    model = RedactionModel()
    app.state.model = model
    yield


app = FastAPI(
    title="Text Redaction API",
    description="An API for redacting sensitive information from text using a pre-trained model.",
    summary="This API provides endpoints for redacting sensitive information from text. It uses a pre-trained model to identify and redact entities such as names, addresses, phone numbers, and more.",
    version="1.0.0",
    lifespan=lifespan,
)
app.add_middleware(RequestMiddleware)
register_exception_handlers(app)
app.include_router(redaction.router)
app.include_router(testing.router)


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
