import environ

from .base import *

env = environ.Env()

environ.Env.read_env(BASE_DIR / ".env")  # noqa: F405

# Django

SECRET_KEY = env("SECRET_KEY")
DEBUG = env.bool("DEBUG", default=True)
ALLOWED_HOSTS = env.list(
    "ALLOWED_HOSTS",
    default=["localhost", "127.0.0.1"],
)

# Database

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",  # noqa: F405
    }
}

# Features

ENABLE_ERROR_TEMPLATES = env.bool(
    "ENABLE_ERROR_TEMPLATES",
    default=False,
)
ENABLE_ADMIN = env.bool("ENABLE_ADMIN", default=True)
ENABLE_API_DOCS = env.bool("ENABLE_API_DOCS", default=True)

# Email

EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"

# Logging

LOG_LEVEL = env("LOG_LEVEL", default="DEBUG")

LOG_DIR = BASE_DIR / "logs"  # noqa: F405
LOG_DIR.mkdir(exist_ok=True)

LOGGING["handlers"]["console"]["level"] = LOG_LEVEL  # noqa: F405

LOGGING["handlers"]["file"] = {  # noqa: F405
    "class": "logging.handlers.TimedRotatingFileHandler",
    "filename": LOG_DIR / "django.log",
    "when": "midnight",
    "interval": 1,
    "backupCount": 30,
    "encoding": "utf-8",
    "formatter": "verbose",
    "level": LOG_LEVEL,
}

LOGGING["root"]["handlers"].append("file")  # noqa: F405
LOGGING["root"]["level"] = LOG_LEVEL  # noqa: F405
