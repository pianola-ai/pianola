import base64
import json
import subprocess
import time

import app_files
import app_token
from conftest import ACCOUNT


def _decode(part: str) -> bytes:
    return base64.urlsafe_b64decode(part + "=" * (-len(part) % 4))


def test_the_jwt_is_signed_with_the_key(key, tmp_path):
    token = app_token.jwt("Iv1abc", key, now=1_000_000)
    header, payload, signature = token.split(".")
    assert json.loads(_decode(payload)) == {"iat": 999_940, "exp": 1_000_540, "iss": "Iv1abc"}
    public = tmp_path / "public.pem"
    subprocess.run(["openssl", "rsa", "-in", str(key), "-pubout", "-out", str(public)], check=True, capture_output=True)
    (tmp_path / "signature").write_bytes(_decode(signature))
    check = subprocess.run(["openssl", "dgst", "-sha256", "-verify", str(public), "-signature", str(tmp_path / "signature")],
                           input=f"{header}.{payload}".encode(), capture_output=True)
    assert check.returncode == 0


def _expiry(seconds_from_now: int) -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() + seconds_from_now))


def test_a_new_token_goes_to_the_cache_and_is_reused(project, fake_github):
    fake_github.routes[("POST", "/app/installations/42/access_tokens")] = (201, {"token": "t1", "expires_at": _expiry(3600)})
    app = app_files.load(project / "config" / "github" / ACCOUNT)
    assert app_token.installation_token(app, fake_github.url) == "t1"
    assert app_token.installation_token(app, fake_github.url) == "t1"
    assert len(fake_github.requests) == 1
    assert fake_github.requests[0]["headers"]["Authorization"].startswith("Bearer ")


def test_a_token_about_to_expire_is_renewed(project, fake_github):
    folder = project / "config" / "github" / ACCOUNT
    (folder / "token.json").write_text(json.dumps({"installation_id": 42, "token": "old", "expires_at": _expiry(120)}))
    fake_github.routes[("POST", "/app/installations/42/access_tokens")] = (201, {"token": "new", "expires_at": _expiry(3600)})
    assert app_token.installation_token(app_files.load(folder), fake_github.url) == "new"
