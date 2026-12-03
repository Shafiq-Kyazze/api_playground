from fastapi.testclient import TestClient

from src.main import app

client = TestClient(app, raise_server_exceptions=False)


def test_read_main():
    """The test endpoint catches the demonstration error and returns successfully."""
    response = client.get("test/")
    assert response.status_code == 200
