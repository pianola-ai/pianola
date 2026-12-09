"""The files of the developer's GitHub App: who the factory acts as on GitHub.

The App belongs to a GitHub account, not to a project, so its files live in a folder of the developer
for that account, ~/.config/pianola/github/<account>/, shared by every project of the account:
  github-app.pem  the private key of the App, written by the registration and read only by openssl
  github.json     client_id, slug, app_id, installation_id, bot_id: none of them is a secret
  token.json      the cache of the installation token, with its expiry
The account of a project is the owner of its remote origin.
"""
import json
import os
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path

KEY_FILE = "github-app.pem"
APP_FILE = "github.json"
TOKEN_FILE = "token.json"
REMOTE = re.compile(r"^(?:git@github\.com:|ssh://git@github\.com/|https://github\.com/)([^/]+)/([^/]+?)(?:\.git)?/?$")


class SetupError(Exception):
    """The files of the App are missing or incomplete, or the project has no GitHub remote. The message
    says what to fix."""


@dataclass(frozen=True)
class App:
    folder: Path
    client_id: str
    slug: str
    installation_id: int
    bot_id: int

    @property
    def key(self) -> Path:
        return self.folder / KEY_FILE

    @property
    def bot_name(self) -> str:
        return f"{self.slug}[bot]"

    @property
    def bot_email(self) -> str:
        return f"{self.bot_id}+{self.slug}[bot]@users.noreply.github.com"


def config_root(environ: dict) -> Path:
    """The folder of Pianola's files of the developer."""
    if environ.get("PIANOLA_CONFIG_HOME"):
        return Path(environ["PIANOLA_CONFIG_HOME"])
    base = environ.get("XDG_CONFIG_HOME") or str(Path(environ.get("HOME") or Path.home()) / ".config")
    return Path(base) / "pianola"


def account_folder(environ: dict, account: str) -> Path:
    return config_root(environ) / "github" / account.lower()


def repository(cwd: Path, run=subprocess.run) -> tuple:
    """The owner and the name of the repository of the remote origin."""
    result = run(["git", "remote", "get-url", "origin"], cwd=cwd, capture_output=True, text=True)
    if result.returncode != 0:
        raise SetupError(f"{cwd} has no remote origin: the account of the GitHub App is the owner of origin")
    match = REMOTE.match(result.stdout.strip())
    if not match:
        raise SetupError(f"the remote origin {result.stdout.strip()} is not a repository of github.com")
    return match.group(1), match.group(2)


def load(folder: Path) -> App:
    path = folder / APP_FILE
    values = read_json(path)
    missing = [name for name in ("client_id", "slug", "installation_id", "bot_id") if not values.get(name)]
    if not path.exists() or missing:
        what = "is missing" if not path.exists() else f"misses {', '.join(missing)}"
        raise SetupError(f"{path} {what}: run the setup of Pianola to register the GitHub App of the account")
    if not (folder / KEY_FILE).exists():
        raise SetupError(f"the private key {folder / KEY_FILE} is missing: run the setup of Pianola again")
    return App(folder, values["client_id"], values["slug"], int(values["installation_id"]), int(values["bot_id"]))


def read_json(path: Path) -> dict:
    if not path.exists():
        return {}
    try:
        values = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        raise SetupError(f"{path} is not valid JSON: {error}") from None
    if not isinstance(values, dict):
        raise SetupError(f"{path} must hold a JSON object")
    return values


def write_private(path: Path, content: str) -> None:
    """Writes a file that only the developer can read, also when it is created for the first time."""
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    descriptor = os.open(temporary, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(descriptor, "w", encoding="utf-8") as file:
        file.write(content)
    os.replace(temporary, path)


def update_json(path: Path, values: dict) -> None:
    write_private(path, json.dumps({**read_json(path), **values}, indent=2) + "\n")
