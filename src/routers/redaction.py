"""Routes that redact sensitive text and return the cleaned result."""

from fastapi import APIRouter, BackgroundTasks, Request, status

from src.db.audit import persist_api_request_log
from src.dependencies.model import ModelDep
from src.schemas.redaction import RedactedResponse, TextIdPath, TextRequestBody

router = APIRouter(
    prefix="/redaction",
    tags=["redaction"],
)


@router.post("/{id}", status_code=status.HTTP_200_OK)
async def redact_text(
    id: TextIdPath,
    request_body: TextRequestBody,
    http_request: Request,
    model: ModelDep,
    background_tasks: BackgroundTasks,
) -> RedactedResponse:
    """Redact sensitive entities from the supplied text.

    Args:
        id (TextIdPath): Identifier for the text being processed.
        request_body (TextRequestBody): Request payload containing the source text and optional labels.
        http_request (Request): Incoming HTTP request metadata.
        model (ModelDep): Redaction model dependency.
        background_tasks (BackgroundTasks): Task queue used to persist audit records asynchronously.

    Returns:
        RedactedResponse: Redacted response payload including the original text and the cleaned version.
    """
    redacted_text, extracted_entities = model.redact_entities(
        request_body.text, labels=request_body.labels, threshold=0.5
    )
    response = RedactedResponse(original_text=request_body.text, redacted_text=redacted_text, id=id)

    background_tasks.add_task(
        persist_api_request_log,
        request_id=http_request.state.request_id,
        endpoint=str(http_request.url.path),
        http_method=http_request.method,
        input_text=request_body.text,
        labels=request_body.labels,
        entities=extracted_entities.get("entities", {}),
        cleaned_data=redacted_text,
        response_payload=response.model_dump(mode="json"),
        status_code=status.HTTP_200_OK,
    )
    return response
