"""The tokens of the App: the JWT signed with its private key, and the installation token, kept in a cache.

The standard library of Python cannot sign with RS256, so openssl signs the JWT. The installation
token lasts one hour: the cache gives it again until five minutes before it expires.
"""
import base64
import json
import subprocess
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

import app_files
from app_files import App, SetupError
from github_api import API, GitHubClient

MARGIN = 5 * 60


def jwt(client_id: str, key: Path, now: float = None, run=subprocess.run) -> str:
    """The JWT that authenticates the App itself: issued a minute ago, against clock drift, valid for nine."""
    now = int(time.time() if now is None else now)
    header = _encode({"alg": "RS256", "typ": "JWT"})
    payload = _encode({"iat": now - 60, "exp": now + 540, "iss": client_id})
    signed = f"{header}.{payload}"
    try:
        result = run(["openssl", "dgst", "-sha256", "-sign", str(key)], input=signed.encode(), capture_output=True)
    except FileNotFoundError:
        raise SetupError("openssl is not installed: it signs the requests of the GitHub App") from None
    if result.returncode != 0:
        raise SetupError(f"openssl cannot sign with {key}: {result.stderr.decode(errors='replace').strip()}")
    return f"{signed}.{_base64(result.stdout)}"


def installation_token(app: App, url: str = API, opener=urllib.request.urlopen, now: float = None,
                       run=subprocess.run) -> str:
    """A token of the installation, from the cache while it lasts, or a new one written to the cache."""
    now = time.time() if now is None else now
    cache = app.folder / app_files.TOKEN_FILE
    cached = app_files.read_json(cache)
    if cached.get("token") and cached.get("installation_id") == app.installation_id \
            and _seconds(cached.get("expires_at", "")) - now > MARGIN:
        return cached["token"]
    client = GitHubClient(url, "Bearer " + jwt(app.client_id, app.key, now, run), opener)
    answer = client.post(f"/app/installations/{app.installation_id}/access_tokens")
    app_files.write_private(cache, json.dumps({"installation_id": app.installation_id, "token": answer["token"],
                                               "expires_at": answer["expires_at"]}) + "\n")
    return answer["token"]


def _seconds(moment: str) -> float:
    try:
        return datetime.strptime(moment, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc).timestamp()
    except ValueError:
        return 0


def _encode(values: dict) -> str:
    return _base64(json.dumps(values, separators=(",", ":")).encode())


def _base64(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()
