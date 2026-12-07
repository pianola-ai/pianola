"""Shared helpers of the tests of plugin/scripts/jira: the script's folder on the path, a fake
client for the operations and a fake Jira on a local HTTP server for the client and the command line."""
import json
import subprocess
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

import pytest

SCRIPT = Path(__file__).resolve().parents[2] / "plugin" / "scripts" / "jira"
sys.path.insert(0, str(SCRIPT))


class FakeClient:
    """Records the calls and answers from a table of (method, path) -> answer."""

    def __init__(self, answers: dict = None):
        self.answers = answers or {}
        self.calls = []

    def _answer(self, method, path, **details):
        self.calls.append((method, path, details))
        answer = self.answers.get((method, path))
        return answer(details) if callable(answer) else answer

    def get(self, path, params=None):
        return self._answer("GET", path, params=params)

    def post(self, path, body):
        return self._answer("POST", path, body=body)

    def put(self, path, body):
        return self._answer("PUT", path, body=body)

    def pages_by_offset(self, path, items, params=None):
        return self._answer("GET", path, params=params)[items]

    def pages_by_token(self, path, items, params):
        return self._answer("GET", path, params=params)[items]


class FakeJira:
    """A local HTTP server that plays Jira: routes (method, path) to (status, body) or to a function of
    the request, and keeps every request it received."""

    def __init__(self):
        self.routes = {}
        self.requests = []
        jira = self

        class Handler(BaseHTTPRequestHandler):
            def _handle(self):
                url = urlparse(self.path)
                length = int(self.headers.get("Content-Length") or 0)
                body = json.loads(self.rfile.read(length)) if length else None
                request = {"method": self.command, "path": url.path, "query": parse_qs(url.query),
                           "headers": dict(self.headers), "body": body}
                jira.requests.append(request)
                route = jira.routes.get((self.command, url.path), (404, {"errorMessages": ["no route"]}))
                status, answer = route(request) if callable(route) else route
                content = b"" if answer is None else json.dumps(answer).encode()
                self.send_response(status)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(content)))
                self.end_headers()
                self.wfile.write(content)

            do_GET = do_POST = do_PUT = _handle

            def log_message(self, *args):
                pass

        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.url = f"http://127.0.0.1:{self.server.server_address[1]}"
        threading.Thread(target=self.server.serve_forever, daemon=True).start()

    def close(self):
        self.server.shutdown()
        self.server.server_close()


@pytest.fixture
def fake_jira():
    jira = FakeJira()
    yield jira
    jira.close()


@pytest.fixture
def project(tmp_path) -> Path:
    """A git repository with a worktree, and the credentials in .pianola/local of the main checkout."""
    main = tmp_path / "main"
    main.mkdir()
    git = lambda *args, cwd=main: subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True)
    git("init", "-q", "-b", "main")
    git("-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit", "-q", "--allow-empty", "-m", "start")
    git("worktree", "add", "-q", str(tmp_path / "worktree"), "-b", "topic")
    local = main / ".pianola" / "local"
    local.mkdir(parents=True)
    (local / "jira.json").write_text(json.dumps({"email": "bot@example.invalid", "token": "secret-token"}))
    return tmp_path
