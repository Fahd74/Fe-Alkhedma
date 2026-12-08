"""Structured request logging with safe request correlation identifiers."""

import json
import logging
import re
import time
from uuid import uuid4

from flask import Flask, g, request

_REQUEST_ID_PATTERN = re.compile(r"^[A-Za-z0-9._-]{1,64}$")


class JsonFormatter(logging.Formatter):
    """Format operational log records as one JSON object per line."""

    def format(self, record: logging.LogRecord) -> str:
        payload = {
            "level": record.levelname.lower(),
            "logger": record.name,
            "message": record.getMessage(),
        }
        for key in ("request_id", "method", "endpoint", "status_code", "duration_ms"):
            value = getattr(record, key, None)
            if value is not None:
                payload[key] = value
        return json.dumps(payload, ensure_ascii=False, separators=(",", ":"))


def configure_logging(app: Flask, level: str) -> None:
    """Set a consistent JSON format for application log output."""
    handler = logging.StreamHandler()
    handler.setFormatter(JsonFormatter())
    app.logger.handlers.clear()
    app.logger.addHandler(handler)
    app.logger.setLevel(getattr(logging, level, logging.INFO))
    app.logger.propagate = False


def register_request_logging(app: Flask) -> None:
    """Attach a safe correlation ID and log request outcomes without payloads."""

    @app.before_request
    def start_request():
        candidate = request.headers.get("X-Request-ID", "")
        g.request_id = candidate if _REQUEST_ID_PATTERN.fullmatch(candidate) else str(uuid4())
        g.request_started_at = time.perf_counter()

    @app.after_request
    def log_request(response):
        duration_ms = round((time.perf_counter() - g.request_started_at) * 1000, 2)
        response.headers["X-Request-ID"] = g.request_id
        app.logger.info(
            "http_request",
            extra={
                "request_id": g.request_id,
                "method": request.method,
                "endpoint": request.endpoint or "unmatched",
                "status_code": response.status_code,
                "duration_ms": duration_ms,
            },
        )
        return response
