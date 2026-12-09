import html
import json
import re
import stat
import threading
import urllib.parse
import urllib.request

import app_files
import registration


def test_the_manifest_asks_for_the_permissions_of_the_factory():
    manifest = registration.manifest("Acme", "http://localhost:1/callback")
    assert manifest["name"] == "pianola-acme"
    assert manifest["public"] is False
    assert manifest["default_permissions"]["pull_requests"] == "write"
    assert "hook_attributes" not in manifest


def test_the_addresses_depend_on_the_kind_of_account():
    assert registration.form_url("acme", "Organization", "s") == "https://github.com/organizations/acme/settings/apps/new?state=s"
    assert registration.form_url("dev", "User", "s") == "https://github.com/settings/apps/new?state=s"
    assert registration.installation_settings_url("dev", "User", 5) == "https://github.com/settings/installations/5"


def test_the_flow_writes_the_key_and_the_ids(tmp_path, fake_github):
    fake_github.routes[("POST", "/app-manifests/the-code/conversions")] = (
        201, {"id": 7, "slug": "pianola-acme", "client_id": "Iv1abc", "pem": "PRIVATE KEY"})
    lines = []
    announced = threading.Event()

    def announce(line):
        lines.append(line)
        announced.set()

    result = {}
    thread = threading.Thread(target=lambda: result.update(registration.register(
        tmp_path, "acme", "Organization", url=fake_github.url, announce=announce)))
    thread.start()
    announced.wait(5)
    base = re.search(r"http://localhost:\d+", lines[0]).group(0)
    page = urllib.request.urlopen(base + "/").read().decode()
    action = html.unescape(re.search(r'action="([^"]+)"', page).group(1))
    assert action.startswith("https://github.com/organizations/acme/settings/apps/new?state=")
    manifest = json.loads(html.unescape(re.search(r'name="manifest" value="([^"]+)"', page).group(1)))
    assert manifest["redirect_url"] == base + "/callback"
    state = urllib.parse.parse_qs(urllib.parse.urlparse(action).query)["state"][0]
    urllib.request.urlopen(f"{base}/callback?state={state}&code=the-code").read()
    thread.join(5)
    assert result == {"client_id": "Iv1abc", "slug": "pianola-acme", "app_id": 7}
    assert (tmp_path / "github-app.pem").read_text() == "PRIVATE KEY"
    assert stat.S_IMODE((tmp_path / "github-app.pem").stat().st_mode) == 0o600
    assert "PRIVATE KEY" not in " ".join(lines)


def test_the_installation_completes_the_app(tmp_path, fake_github, key):
    (tmp_path / "github-app.pem").write_bytes(key.read_bytes())
    app_files.update_json(tmp_path / "github.json", {"client_id": "Iv1abc", "slug": "pianola-acme", "app_id": 7})
    fake_github.routes[("GET", "/app/installations")] = (200, [{"id": 41, "account": {"login": "other"}},
                                                               {"id": 42, "account": {"login": "Acme"}}])
    fake_github.routes[("GET", "/users/pianola-acme%5Bbot%5D")] = (200, {"id": 99, "type": "Bot"})
    registration.installation(tmp_path, "acme", fake_github.url)
    app = app_files.load(tmp_path)
    assert (app.installation_id, app.bot_id) == (42, 99)
