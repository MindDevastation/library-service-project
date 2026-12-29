"""Isolated test configuration; never load real provider credentials."""

import os
import secrets

os.environ.update(
    DJANGO_SECRET_KEY=secrets.token_urlsafe(48),
    DJANGO_DEBUG="false",
    DJANGO_ALLOWED_HOSTS="localhost,127.0.0.1,testserver",
    POSTGRES_DB="unused",
    POSTGRES_USER="unused",
    POSTGRES_PASSWORD="unused-test-placeholder",
    POSTGRES_HOST="127.0.0.1",
    POSTGRES_DB_PORT="5432",
    EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend",
    EMAIL_HOST="localhost",
    EMAIL_PORT="25",
    EMAIL_HOST_USER="",
    EMAIL_HOST_PASSWORD="",
    DEFAULT_FROM_EMAIL="test@example.invalid",
    BOT_TOKEN="123456:offline_test_placeholder",
    STRIPE_PUBLIC_KEY="test-placeholder",
    STRIPE_SECRET_KEY="test-placeholder",
    PAYPAL_CLIENT_ID="test-placeholder",
    PAYPAL_SECRET="test-placeholder",
    PAYPAL_MODE="sandbox",
    DATABASE_URL="postgresql://127.0.0.1:5432/unused",
)

from .settings import *  # noqa: E402,F401,F403

DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": ":memory:"}}
EMAIL_BACKEND = "django.core.mail.backends.locmem.EmailBackend"
CELERY_TASK_ALWAYS_EAGER = True
CELERY_BROKER_URL = "memory://"
CELERY_RESULT_BACKEND = "cache+memory://"
TEST_RUNNER = "library.test_runner.OfflineTestRunner"
