"""Vercel settings. The host sets VERCEL=1, so manage.py and wsgi.py choose this module there."""
import os

from .common import env

# Addresses Vercel gives the project. Own domains go in DJANGO_ALLOWED_HOSTS.
_hosts = env.list("DJANGO_ALLOWED_HOSTS", default=[])
for _name in ("VERCEL_PROJECT_PRODUCTION_URL", "VERCEL_BRANCH_URL", "VERCEL_URL"):
    if (_host := env(_name, default="")) and _host not in _hosts:
        _hosts.append(_host)
os.environ["DJANGO_ALLOWED_HOSTS"] = ",".join(_hosts)

from .production import *  # noqa: E402,F403
from .production import DATABASES  # noqa: E402

# Vercel ends HTTPS itself and replaces X-Forwarded-For with the visitor's address.
TRUST_PROXY = True
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")

# A pooled connection cannot keep a server-side cursor between queries.
DATABASES["default"]["DISABLE_SERVER_SIDE_CURSORS"] = True

# The disk is temporary, so uploads need Cloudinary.
UPLOADS_READY = bool(env("CLOUDINARY_URL", default=""))
