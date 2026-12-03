from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from src.db.base import Base
from src.db.models import APIRequestLog


def test_api_request_log_model_tracks_request_payload():
    """When an API request log is created and persisted,
    then the stored payload and metadata remain available with the expected values."""
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(bind=engine)
    SessionLocal = sessionmaker(bind=engine)

    with SessionLocal() as session:
        log = APIRequestLog(
            request_id="req-123",
            endpoint="/redaction/42",
            http_method="POST",
            input_text="John Doe was born on Jan 1, 1990 and his email is john@example.com",
            labels=["person", "email", "date_of_birth"],
            entities={
                "person": [{"text": "John Doe"}],
                "email": [{"text": "john@example.com"}],
            },
            cleaned_data="[PERSON] was born on [DATE_OF_BIRTH] and his email is [EMAIL]",
            response_payload={
                "id": 42,
                "redacted_text": "[PERSON] was born on [DATE_OF_BIRTH] and his email is [EMAIL]",
            },
            status_code=200,
        )
        session.add(log)
        session.commit()

        saved_log = session.query(APIRequestLog).one()

    assert saved_log.request_id == "req-123"
    assert saved_log.input_text == "John Doe was born on Jan 1, 1990 and his email is john@example.com"
    assert saved_log.labels == ["person", "email", "date_of_birth"]
    assert saved_log.entities is not None
    assert saved_log.entities["person"][0]["text"] == "John Doe"
    assert saved_log.cleaned_data == "[PERSON] was born on [DATE_OF_BIRTH] and his email is [EMAIL]"
    assert saved_log.status_code == 200
