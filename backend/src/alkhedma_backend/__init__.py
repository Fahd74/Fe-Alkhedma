"""Flask application factory for the Alkhedma Backend."""

from flask import Flask

from alkhedma_backend.api.health import health_blueprint
from alkhedma_backend.config import Config
from alkhedma_backend.infrastructure.logging import configure_logging, register_request_logging


def create_app(config: type[Config] = Config) -> Flask:
    """Create and configure the Flask application."""
    app = Flask(__name__)
    app.config.from_object(config)

    configure_logging(app, app.config["LOG_LEVEL"])
    register_request_logging(app)
    app.register_blueprint(health_blueprint)

    return app
