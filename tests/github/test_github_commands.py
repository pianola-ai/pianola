"""The script as the agents run it: python3 <plugin folder>/scripts/github, from a worktree, against a fake GitHub."""
import os
import subprocess
import sys
import time
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[2] / "plugin" / "scripts" / "github"


def run(project, fake_github, *args, extra_path=None):
    environ = {"PATH": os.pathsep.join(filter(None, [extra_path, os.environ["PATH"]])), "HOME": str(project),
               "PIANOLA_CONFIG_HOME": str(project / "config"), "PIANOLA_GITHUB_API_URL": fake_github.url}
    return subprocess.run([sys.executable, str(SCRIPT), *args], cwd=project / "worktree", capture_output=True,
                          text=True, env=environ)


@pytest.fixture
def token_route(fake_github):
    expiry = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() + 3600))
    fake_github.routes[("POST", "/app/installations/42/access_tokens")] = (201, {"token": "secret-token", "expires_at": expiry})


def test_identity_prints_the_bot(project, fake_github, token_route):
    fake_github.routes[("GET", "/repos/acme/shop")] = (200, {"full_name": "acme/shop"})
    result = run(project, fake_github, "identity")
    assert (result.returncode, result.stdout.strip()) == (0, "pianola-acme[bot]"), result.stderr
    assert fake_github.requests[-1]["headers"]["Authorization"] == "Bearer secret-token"


def test_identity_says_when_the_repository_is_not_in_the_installation(project, fake_github, token_route):
    result = run(project, fake_github, "identity")
    assert result.returncode == 1
    assert "add the repository to the installation" in result.stderr
    assert "secret-token" not in result.stderr + result.stdout


def test_without_the_app_it_sends_to_the_setup(project, fake_github):
    (project / "config" / "github" / "acme" / "github.json").unlink()
    result = run(project, fake_github, "identity")
    assert result.returncode == 2
    assert "run the setup of Pianola" in result.stderr


def test_git_commits_as_the_bot(project, fake_github, token_route):
    (project / "worktree" / "a.txt").write_text("a")
    subprocess.run(["git", "add", "a.txt"], cwd=project / "worktree", check=True)
    result = run(project, fake_github, "git", "commit", "-q", "-m", "change")
    assert result.returncode == 0, result.stderr
    log = subprocess.run(["git", "log", "-1", "--format=%an <%ae> / %cn <%ce>"], cwd=project / "worktree",
                         capture_output=True, text=True).stdout.strip()
    bot = "pianola-acme[bot] <99+pianola-acme[bot]@users.noreply.github.com>"
    assert log == f"{bot} / {bot}"


def test_git_gives_the_token_to_github_over_https(project, fake_github, token_route):
    fill = subprocess.run([sys.executable, str(SCRIPT), "git", "credential", "fill"], cwd=project / "worktree",
                          input="protocol=https\nhost=github.com\n\n", capture_output=True, text=True,
                          env={"PATH": os.environ["PATH"], "HOME": str(project),
                               "PIANOLA_CONFIG_HOME": str(project / "config"), "PIANOLA_GITHUB_API_URL": fake_github.url})
    assert fill.returncode == 0, fill.stderr
    assert "username=x-access-token" in fill.stdout and "password=secret-token" in fill.stdout


def test_git_turns_the_ssh_remote_into_https(project, fake_github, token_route):
    result = run(project, fake_github, "git", "ls-remote", "--get-url", "origin")
    assert result.stdout.strip() == "https://github.com/acme/shop.git"


def test_gh_gets_the_token(project, fake_github, token_route, tmp_path):
    fake = tmp_path / "bin"
    fake.mkdir()
    (fake / "gh").write_text('#!/bin/sh\necho "args=$* token=$GH_TOKEN"\n')
    (fake / "gh").chmod(0o755)
    result = run(project, fake_github, "gh", "pr", "view", "8", extra_path=str(fake))
    assert result.stdout.strip() == "args=pr view 8 token=secret-token"
