"""Local development settings."""
from .common import *  # noqa: F403
from .common import BASE_DIR, env

env.read_env(BASE_DIR / ".env")
SECRET_KEY = env("DJANGO_SECRET_KEY")
DEBUG = env.bool("DJANGO_DEBUG", default=True)
ALLOWED_HOSTS = env.list("DJANGO_ALLOWED_HOSTS", default=["127.0.0.1", "localhost"])
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}
EMAIL_BACKEND = "django.core.mail.backends.locmem.EmailBackend"
LOCAL_CONCEPTS = DEBUG

DEMO_MODE = DEBUG and env.bool("DEMO_MODE", default=False)
if DEMO_MODE:
    ALLOWED_HOSTS = ["localhost", "127.0.0.1", "[::1]"]
    ALLOW_INDEXING = False
    MIDDLEWARE = ["demo.middleware.LocalPreview", *MIDDLEWARE]
    LOCAL_CONCEPTS = False
