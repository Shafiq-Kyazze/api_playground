"""Pydantic schemas that define redaction request and response payloads."""

from typing import Annotated

from fastapi import Body, Path
from fastapi.openapi.models import Example
from pydantic import BaseModel, Field

DEFAULT_REDACTION_LABELS = [
    "person",
    "date_of_birth",
    "email",
    "phone_number",
    "address",
    "city",
    "state_or_region",
    "postal_code",
    "country",
]


class TextRequest(BaseModel):
    """Request body for the redaction endpoint.

    Attributes:
        text: The raw text to be redacted.
        labels: The entity types to look for during redaction.
    """

    text: str = Field(description="The text to be redacted")
    labels: list[str] = Field(
        default=DEFAULT_REDACTION_LABELS,
        description="Optional entity labels to redact. If omitted, the default PII labels are used.",
    )


class RedactedResponse(BaseModel):
    """Response body for the redaction endpoint.

    Attributes:
        original_text: The text before redaction.
        redacted_text: The text after redaction.
        id: The ID of the text that was redacted.
    """

    original_text: str = Field(description="The original text before redaction")
    redacted_text: str = Field(description="The text after redaction")
    id: int = Field(description="The ID of the text that was redacted")


REDACT_EXAMPLES: dict[str, Example] = {
    "with_labels": {
        "summary": "With labels example",
        "value": {
            "text": "My name is namukasa from Tororo, call em on 0766465625625",
            "labels": ["person", "phone_number"],
        },
    },
    "without_labels": {
        "summary": "Without labels example",
        "value": {
            "text": "John Doe was born on January 1, 1990 in London, United Kingdom. You can reach him at john.doe@example.com"
        },
    },
}

TextIdPath = Annotated[
    int,
    Path(description="The ID of the text to redact", title="Text ID", example=7),
]

TextRequestBody = Annotated[
    TextRequest,
    Body(
        description="The text to be redacted",
        title="Text to Redact",
        openapi_examples=REDACT_EXAMPLES,
    ),
]
