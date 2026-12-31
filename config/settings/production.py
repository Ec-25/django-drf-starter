import environ

from .base import *
from .base import LOGGING  # Explicit imports for Ruff (F405).

env = environ.Env()

# Django

SECRET_KEY = env("SECRET_KEY")
DEBUG = env.bool("DEBUG", default=False)
ALLOWED_HOSTS = env.list("ALLOWED_HOSTS")

# Security
SECURE_SSL_REDIRECT = env.bool("SECURE_SSL_REDIRECT", default=True)

SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")

SESSION_COOKIE_SECURE = env.bool("SESSION_COOKIE_SECURE", default=True)
CSRF_COOKIE_SECURE = env.bool("CSRF_COOKIE_SECURE", default=True)

SECURE_HSTS_SECONDS = env.int("SECURE_HSTS_SECONDS", default=31536000)

# Database

DATABASES = {
    "default": env.db("DATABASE_URL"),
}

# Features

ENABLE_ERROR_TEMPLATES = env.bool(
    "ENABLE_ERROR_TEMPLATES",
    default=False,
)
ENABLE_ADMIN = env.bool("ENABLE_ADMIN", default=False)
ENABLE_API_DOCS = env.bool("ENABLE_API_DOCS", default=False)

# Email

EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"

EMAIL_HOST = env("EMAIL_HOST", default="")
EMAIL_PORT = env.int("EMAIL_PORT", default=587)

EMAIL_USE_TLS = env.bool("EMAIL_USE_TLS", default=True)
EMAIL_USE_SSL = env.bool("EMAIL_USE_SSL", default=False)

EMAIL_HOST_USER = env("EMAIL_HOST_USER", default="")
EMAIL_HOST_PASSWORD = env("EMAIL_HOST_PASSWORD", default="")

DEFAULT_FROM_EMAIL = env(
    "DEFAULT_FROM_EMAIL",
    default="noreply@example.com",
)

# Logging

LOG_LEVEL = env("LOG_LEVEL", default="INFO")

LOGGING["handlers"]["console"]["level"] = LOG_LEVEL
LOGGING["root"]["level"] = LOG_LEVEL
