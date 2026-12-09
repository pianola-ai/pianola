import json
import stat

import pytest

import app_files
from app_files import SetupError
from conftest import ACCOUNT


@pytest.mark.parametrize("remote", ["git@github.com:acme/shop.git", "ssh://git@github.com/acme/shop.git",
                                    "https://github.com/acme/shop", "https://github.com/acme/shop.git"])
def test_the_repository_of_origin(project, remote):
    import subprocess
    subprocess.run(["git", "remote", "set-url", "origin", remote], cwd=project / "main", check=True)
    assert app_files.repository(project / "worktree") == ("acme", "shop")


def test_a_remote_outside_github_is_refused(project):
    import subprocess
    subprocess.run(["git", "remote", "set-url", "origin", "git@gitlab.com:acme/shop.git"], cwd=project / "main", check=True)
    with pytest.raises(SetupError, match="not a repository of github.com"):
        app_files.repository(project / "main")


def test_the_folder_of_the_account():
    environ = {"HOME": "/home/dev"}
    assert str(app_files.account_folder(environ, "Acme")) == "/home/dev/.config/pianola/github/acme"
    assert str(app_files.account_folder({**environ, "XDG_CONFIG_HOME": "/x"}, "acme")) == "/x/pianola/github/acme"


def test_the_app_and_its_bot(project):
    app = app_files.load(project / "config" / "github" / ACCOUNT)
    assert (app.bot_name, app.bot_email) == ("pianola-acme[bot]", "99+pianola-acme[bot]@users.noreply.github.com")


def test_an_app_without_installation_sends_to_the_setup(tmp_path):
    (tmp_path / "github.json").write_text(json.dumps({"client_id": "Iv1", "slug": "s"}))
    with pytest.raises(SetupError, match="installation_id, bot_id"):
        app_files.load(tmp_path)


def test_private_files_are_readable_only_by_the_developer(tmp_path):
    path = tmp_path / "deep" / "token.json"
    app_files.write_private(path, "{}")
    assert stat.S_IMODE(path.stat().st_mode) == 0o600
