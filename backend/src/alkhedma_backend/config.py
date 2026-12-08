"""Environment-backed application configuration."""

import os


class Config:
    """Configuration shared by local and hosted Backend environments."""

    APP_ENV = os.environ.get("APP_ENV", "development")
    LOG_LEVEL = os.environ.get("LOG_LEVEL", "INFO").upper()
    DEBUG = APP_ENV == "development" and os.environ.get("FLASK_DEBUG", "false").lower() == "true"
    SECRET_KEY = os.environ.get("APP_SECRET_KEY")
