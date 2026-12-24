"""OAuth 2.0 authorization-code + PKCE helpers.

No secrets live here. Client registration, where the server advertises
dynamic client registration, and the athlete's Google sign-in and
consent happen in the browser. Garmin authorization is a separate
consent on Garmin's own page; an agent never sees Garmin credentials.
"""
from __future__ import annotations

import base64
import hashlib
import secrets
import urllib.parse


def make_pkce_pair() -> tuple[str, str]:
    """Return (code_verifier, code_challenge) for PKCE S256."""
    verifier = secrets.token_urlsafe(64)
    digest = hashlib.sha256(verifier.encode()).digest()
    challenge = base64.urlsafe_b64encode(digest).rstrip(b"=").decode()
    return verifier, challenge


def authorization_url(
    authorization_endpoint: str,
    client_id: str,
    redirect_uri: str,
    scopes: list[str],
    code_challenge: str,
    state: str | None = None,
) -> str:
    """Build the authorization URL from server-advertised metadata.

    Read authorization_endpoint from the server's authorization-server
    metadata document. Do not hard-code endpoints from examples.
    """
    params = {
        "response_type": "code",
        "client_id": client_id,
        "redirect_uri": redirect_uri,
        "scope": " ".join(scopes),
        "code_challenge": code_challenge,
        "code_challenge_method": "S256",
        "state": state or secrets.token_urlsafe(24),
    }
    return authorization_endpoint + "?" + urllib.parse.urlencode(params)
