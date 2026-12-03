"""Utilities for writing API request audit entries to the database."""

from __future__ import annotations

from typing import Any

from src import logger
from src.db.models import APIRequestLog
from src.db.session import SessionLocal


def persist_api_request_log(
    request_id: str,
    endpoint: str,
    http_method: str,
    input_text: str,
    labels: list[str] | None = None,
    entities: dict[str, Any] | None = None,
    cleaned_data: str | None = None,
    response_payload: dict[str, Any] | None = None,
    status_code: int = 200,
) -> None:
    """Persist an API request audit record to the database.

    Args:
        request_id (str): Unique request identifier.
        endpoint (str): Incoming route path.
        http_method (str): HTTP verb used for the request.
        input_text (str): Original payload text received by the API.
        labels (list[str] | None): Labels requested for detection.
        entities (dict[str, Any] | None): Extracted entity payload from the model.
        cleaned_data (str | None): Final redacted output text.
        response_payload (dict[str, Any] | None): JSON payload sent back to the client.
        status_code (int): HTTP status returned by the request.

    Returns:
        None
    """
    import time

    time.sleep(10)  # Simulate a delay for demonstration purposes
    with SessionLocal() as session:
        try:
            log = APIRequestLog(
                request_id=request_id,
                endpoint=endpoint,
                http_method=http_method,
                input_text=input_text,
                labels=labels,
                entities=entities,
                cleaned_data=cleaned_data,
                response_payload=response_payload,
                status_code=status_code,
            )
            session.add(log)
            session.commit()
            logger.debug(f"Persisted API request log for request_id={request_id}")
        except Exception:
            session.rollback()
            raise
