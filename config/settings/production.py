import environ

from .base import *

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

# Logging

LOG_LEVEL = env("LOG_LEVEL", default="INFO")

LOGGING["handlers"]["console"]["level"] = LOG_LEVEL  # noqa: F405
LOGGING["root"]["level"] = LOG_LEVEL  # noqa: F405
