"""Testing routes used to exercise error handling and operational checks."""

from fastapi import APIRouter

from src import logger

router = APIRouter(
    prefix="/test",
    tags=["test"],
)


@router.get("/")
async def testing() -> None:
    """Test endpoint to demonstrate exception handling."""
    try:
        raise ValueError("This is a test error to demonstrate exception handling.")
    except ValueError as error:
        logger.critical(f"This is a test error to demonstrate exception handling: With the following reason: {error}")
