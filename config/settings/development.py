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
