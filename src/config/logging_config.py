"""Logging configuration for local and deployed application environments."""

import inspect
import logging
import os
import sys
from typing import Any

from loguru import logger


class InterceptHandler(logging.Handler):
    """Route stdlib logging (uvicorn, urllib3, etc.) through loguru."""

    def emit(self, record: logging.LogRecord) -> None:
        frame, depth = inspect.currentframe(), 0
        while frame and (depth == 0 or frame.f_code.co_filename == logging.__file__):
            frame = frame.f_back
            depth += 1

        logger.opt(
            depth=depth,
            exception=record.exc_info,
        ).log(
            record.levelname,
            record.getMessage(),
        )


def configure_logging() -> Any:
    """Configure application logging for local or production environments."""
    logger.remove()
    environment = os.getenv("ENVIRONMENT", "local").lower()
    if environment == "local":
        logger.add(
            sys.stderr,
            level="TRACE",
            format=(
                "<green>{time:HH:mm:ss.SSS}</green> | "
                "<level>{level: <8}</level> | "
                "<magenta>{name}</magenta>:"
                "<cyan>{function}</cyan>:"
                "<cyan>{line}</cyan> | "
                "<yellow>{extra}</yellow> |"
                "<level>{message}</level> | "
            ),
            colorize=True,
            backtrace=True,
            diagnose=True,
            enqueue=False,
        )
    elif environment in ["production", "staging", "integration", "preproduction", "qa"]:
        logger.add(
            sys.stdout,
            level="INFO",
            serialize=True,
            enqueue=True,
            backtrace=False,
            diagnose=False,
        )
    else:
        raise ValueError(
            f"Invalid ENVIRONMENT value: {environment}. Must be one of: "
            "'local', 'production', 'staging', 'integration', 'preproduction', or 'qa'."
        )
    # logging.basicConfig(handlers=[InterceptHandler()], level=0, force=True)
    return logger


loguru_logger = configure_logging()
