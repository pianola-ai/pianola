"""The developer's authentication bundle for Jira: who the factory acts as.

The bundle lives in .pianola/local/jira.json, in the main checkout of the project, so that it is
found from any worktree. Environment variables replace its fields one by one, so that a pipeline
can give the whole bundle without a file.
"""
import json
import subprocess
from dataclasses import dataclass, field
from pathlib import Path

FILE_NAME = "jira.json"
TOKEN_TYPES = ("api_token", "service_account")
ENVIRONMENT = {"email": "PIANOLA_JIRA_EMAIL", "token": "PIANOLA_JIRA_TOKEN", "token_type": "PIANOLA_JIRA_TOKEN_TYPE"}


class CredentialsError(Exception):
    """The bundle is missing or incomplete. The message says what to fix."""


@dataclass(frozen=True)
class Credentials:
    email: str
    token: str = field(repr=False)
    token_type: str = "api_token"

    @property
    def is_service_account(self) -> bool:
        return self.token_type == "service_account"


def local_folder(cwd: Path, run=subprocess.run) -> Path:
    """The folder .pianola/local of the main checkout, also when cwd is inside a worktree."""
    result = run(["git", "rev-parse", "--path-format=absolute", "--git-common-dir"], cwd=cwd,
                 capture_output=True, text=True)
    if result.returncode != 0:
        raise CredentialsError(f"{cwd} is not inside a git repository: the credentials are looked for in"
                               " .pianola/local/ of the project")
    return Path(result.stdout.strip()).parent / ".pianola" / "local"


def load(folder: Path, environ: dict) -> Credentials:
    path = folder / FILE_NAME
    values = _read_file(path)
    for name, variable in ENVIRONMENT.items():
        if environ.get(variable):
            values[name] = environ[variable]
    missing = [name for name in ("email", "token") if not values.get(name)]
    if missing:
        raise CredentialsError(f"missing {' and '.join(missing)} of the Jira account: write {path} as"
                               ' {"email": "...", "token": "...", "token_type": "api_token"}, or set'
                               f" {' and '.join(ENVIRONMENT[name] for name in missing)}")
    token_type = values.get("token_type") or "api_token"
    if token_type not in TOKEN_TYPES:
        raise CredentialsError(f"token_type is {token_type!r}: it must be one of {', '.join(TOKEN_TYPES)}")
    return Credentials(email=values["email"], token=values["token"], token_type=token_type)


def _read_file(path: Path) -> dict:
    if not path.exists():
        return {}
    try:
        values = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        raise CredentialsError(f"{path} is not valid JSON: {error}") from None
    if not isinstance(values, dict):
        raise CredentialsError(f"{path} must hold a JSON object")
    return values
