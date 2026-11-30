#!/usr/bin/env python
ALLOWED_HOSTS = ["eco-life-1-ikn7.onrender.com", "127.0.0.1", "localhost"]

CSRF_TRUSTED_ORIGINS = [
    "https://eco-life-1-ikn7.onrender.com",
]

SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
