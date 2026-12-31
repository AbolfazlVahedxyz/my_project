"""Shared network helpers for the agent.

``ca_verify()`` decides which CA bundle ``requests`` should use.

Some sandboxes / corporate networks intercept TLS with a custom certificate
that is present in the system bundle but not in certifi's, so hard-coding
``certifi.where()`` breaks every HTTPS call there while plain
``requests`` works on machines whose system store is the default.  The order
below keeps both worlds working:

1. ``REQUESTS_CA_BUNDLE`` / ``CURL_CA_BUNDLE`` when set (explicit wins),
2. the system bundle when it exists,
3. otherwise fall back to ``True`` (requests default, i.e. certifi).
"""
from __future__ import annotations

import os

SYSTEM_BUNDLE = "/etc/ssl/certs/ca-certificates.crt"


def ca_verify():
    env = os.environ.get("REQUESTS_CA_BUNDLE") or os.environ.get("CURL_CA_BUNDLE")
    if env:
        return env
    if os.path.exists(SYSTEM_BUNDLE):
        return SYSTEM_BUNDLE
    return True
