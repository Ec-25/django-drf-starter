import environ

from .base import *

env = environ.Env()

# Django

SECRET_KEY = env("SECRET_KEY")
DEBUG = env.bool("DEBUG", default=False)
ALLOWED_HOSTS = env.list("ALLOWED_HOSTS")

# Features

ENABLE_ADMIN = env.bool("ENABLE_ADMIN", default=False)
ENABLE_API_DOCS = env.bool("ENABLE_API_DOCS", default=False)
