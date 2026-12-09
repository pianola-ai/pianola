"""The registration of the developer's GitHub App with the manifest flow, and the reading of its installation.

register: a server on localhost sends the manifest to GitHub; the developer creates the App in the
browser; GitHub comes back to localhost with a code, which becomes the private key and the ids of the
App, written to the folder of the account without being printed.
installation: after the developer has installed the App, reads the installation of the account and the
id of the bot, and completes github.json.
"""
import html
import json
import secrets
import subprocess
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

import app_files
from app_files import SetupError
from app_token import jwt
from github_api import API, WEB, GitHubClient

PERMISSIONS = {"actions": "read", "checks": "read", "statuses": "read",
               "contents": "write", "issues": "write", "pull_requests": "write"}
NAME_LIMIT = 34


def account_kind(account: str, url: str = API, opener=urllib.request.urlopen) -> str:
    """Organization or User: the address of the form and of the installation settings depend on it."""
    return GitHubClient(url, opener=opener).get(f"/users/{urllib.parse.quote(account)}")["type"]


def manifest(account: str, redirect_url: str, web: str = WEB) -> dict:
    return {"name": f"pianola-{account}"[:NAME_LIMIT].lower(), "url": f"{web}/{account}",
            "redirect_url": redirect_url, "public": False, "default_permissions": PERMISSIONS}


def form_url(account: str, kind: str, state: str, web: str = WEB) -> str:
    place = f"/organizations/{account}" if kind == "Organization" else ""
    return f"{web}{place}/settings/apps/new?state={state}"


def install_url(slug: str, web: str = WEB) -> str:
    return f"{web}/apps/{slug}/installations/new"


def installation_settings_url(account: str, kind: str, installation_id: int, web: str = WEB) -> str:
    place = f"/organizations/{account}" if kind == "Organization" else ""
    return f"{web}{place}/settings/installations/{installation_id}"


def convert(code: str, folder: Path, url: str = API, opener=urllib.request.urlopen) -> dict:
    """Turns the code of the manifest flow into the App: writes the key and github.json, returns the ids."""
    app = GitHubClient(url, opener=opener).post(f"/app-manifests/{urllib.parse.quote(code)}/conversions")
    app_files.write_private(folder / app_files.KEY_FILE, app["pem"])
    values = {"client_id": app["client_id"], "slug": app["slug"], "app_id": app["id"]}
    app_files.update_json(folder / app_files.APP_FILE, values)
    return values


def register(folder: Path, account: str, kind: str, port: int = 0, url: str = API, web: str = WEB,
             opener=urllib.request.urlopen, announce=print) -> dict:
    """Serves the manifest on localhost and waits for GitHub to come back with the code."""
    state = secrets.token_urlsafe(24)
    outcome = {}

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            address = urllib.parse.urlparse(self.path)
            query = urllib.parse.parse_qs(address.query)
            if address.path == "/":
                redirect = f"http://localhost:{server.server_address[1]}/callback"
                value = html.escape(json.dumps(manifest(account, redirect, web)), quote=True)
                self._reply(f'<form id="f" method="post" action="{html.escape(form_url(account, kind, state, web))}">'
                            f'<input type="hidden" name="manifest" value="{value}">'
                            f'<button>Register the GitHub App of Pianola</button></form>'
                            f'<script>document.getElementById("f").submit()</script>')
            elif address.path == "/callback" and query.get("state") == [state] and query.get("code"):
                try:
                    outcome.update(convert(query["code"][0], folder, url, opener))
                except Exception as error:
                    outcome["error"] = str(error)
                    return self._reply(f"The registration failed: {html.escape(str(error))}", 500)
                link = install_url(outcome["slug"], web)
                self._reply(f'The App {html.escape(outcome["slug"])} is registered. '
                            f'Now <a href="{html.escape(link)}">install it</a> on the repositories of the project.')
            else:
                self._reply("Not found.", 404)

        def _reply(self, body: str, status: int = 200):
            content = body.encode()
            self.send_response(status)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(content)))
            self.end_headers()
            self.wfile.write(content)

        def log_message(self, *args):
            pass

    server = HTTPServer(("127.0.0.1", port), Handler)
    announce(f"open http://localhost:{server.server_address[1]}/ in the browser to register the GitHub App")
    try:
        while not outcome:
            server.handle_request()
    finally:
        server.server_close()
    if "error" in outcome:
        raise SetupError(f"the registration of the GitHub App failed: {outcome['error']}")
    return outcome


def installation(folder: Path, account: str, url: str = API, opener=urllib.request.urlopen,
                 run=subprocess.run) -> dict:
    """Finds the installation of the App on the account and the id of its bot, and writes them."""
    values = app_files.read_json(folder / app_files.APP_FILE)
    if not values.get("client_id") or not values.get("slug"):
        raise SetupError(f"the GitHub App of {account} is not registered: run the registration first")
    token = jwt(values["client_id"], folder / app_files.KEY_FILE, run=run)
    found = [item for item in GitHubClient(url, "Bearer " + token, opener).get("/app/installations")
             if item["account"]["login"].lower() == account.lower()]
    if not found:
        raise SetupError(f"the GitHub App {values['slug']} is not installed on {account}:"
                         f" install it at {install_url(values['slug'])}")
    bot = GitHubClient(url, opener=opener).get(f"/users/{urllib.parse.quote(values['slug'] + '[bot]')}")
    update = {"installation_id": found[0]["id"], "bot_id": bot["id"]}
    app_files.update_json(folder / app_files.APP_FILE, update)
    return {**values, **update}
