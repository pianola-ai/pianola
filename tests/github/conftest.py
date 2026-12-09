import json
import subprocess
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

import pytest

SCRIPT = Path(__file__).resolve().parents[2] / "plugin" / "scripts" / "github"
sys.path.insert(0, str(SCRIPT))

ACCOUNT = "acme"


class FakeGitHub:
    """A local HTTP server that plays the API of GitHub: routes (method, path) to (status, body) or to a
    function of the request, and keeps every request it received."""

    def __init__(self):
        self.routes = {}
        self.requests = []
        github = self

        class Handler(BaseHTTPRequestHandler):
            def _handle(self):
                url = urlparse(self.path)
                length = int(self.headers.get("Content-Length") or 0)
                body = json.loads(self.rfile.read(length)) if length else None
                request = {"method": self.command, "path": url.path, "query": parse_qs(url.query),
                           "headers": dict(self.headers), "body": body}
                github.requests.append(request)
                route = github.routes.get((self.command, url.path), (404, {"message": "Not Found"}))
                status, answer = route(request) if callable(route) else route
                content = b"" if answer is None else json.dumps(answer).encode()
                self.send_response(status)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(content)))
                self.end_headers()
                self.wfile.write(content)

            do_GET = do_POST = _handle

            def log_message(self, *args):
                pass

        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.url = f"http://127.0.0.1:{self.server.server_address[1]}"
        threading.Thread(target=self.server.serve_forever, daemon=True).start()

    def close(self):
        self.server.shutdown()
        self.server.server_close()


@pytest.fixture
def fake_github():
    github = FakeGitHub()
    yield github
    github.close()


@pytest.fixture
def key(tmp_path) -> Path:
    path = tmp_path / "key.pem"
    subprocess.run(["openssl", "genrsa", "-out", str(path), "2048"], check=True, capture_output=True)
    return path


def git(*args, cwd):
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True).stdout


@pytest.fixture
def project(tmp_path, key) -> Path:
    """A repository whose origin is an SSH remote of github.com, with a worktree, and the files of the
    App of its account in the folder of the developer, tmp_path/config."""
    main = tmp_path / "main"
    main.mkdir()
    git("init", "-q", "-b", "main", cwd=main)
    git("-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit", "-q", "--allow-empty", "-m", "start", cwd=main)
    git("remote", "add", "origin", f"git@github.com:{ACCOUNT}/shop.git", cwd=main)
    git("worktree", "add", "-q", str(tmp_path / "worktree"), "-b", "topic", cwd=main)
    folder = tmp_path / "config" / "github" / ACCOUNT
    folder.mkdir(parents=True)
    (folder / "github-app.pem").write_bytes(key.read_bytes())
    (folder / "github.json").write_text(json.dumps({"client_id": "Iv1abc", "slug": "pianola-acme", "app_id": 7,
                                                     "installation_id": 42, "bot_id": 99}))
    return tmp_path
