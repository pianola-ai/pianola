"""Tests of the outcomes of plugin/scripts/merge-turn.py, each on a temporary repository."""
import os
import subprocess
import sys
import time
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parent.parent / "plugin" / "scripts" / "merge-turn.py"
ENV = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.invalid",
       "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.invalid",
       "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1"}
LONG_AGO = int(time.time()) - 3600

MERGE = "git push -q origin topic:main"
MERGE_AFTER_OTHER = (
    "git checkout -q main && git commit -q --allow-empty -m other && git merge -q --no-ff -m ours topic"
    " && git push -q origin main"
)


class Repo:
    """A bare origin and a clone with the branches main and topic, topic one commit ahead."""

    def __init__(self, folder: Path):
        self.work = folder / "work"
        self.git("init", "-q", "--bare", "-b", "main", str(folder / "origin.git"), cwd=folder)
        self.git("clone", "-q", str(folder / "origin.git"), str(self.work), cwd=folder)
        self.git("checkout", "-q", "-b", "main")
        self.git("commit", "-q", "--allow-empty", "-m", "start")
        self.git("push", "-q", "origin", "main")
        self.git("checkout", "-q", "-b", "topic")
        self.head = self.commit("topic", "work")

    def git(self, *args, cwd=None) -> str:
        return subprocess.run(["git", *args], cwd=cwd or self.work, env=ENV, check=True,
                              capture_output=True, text=True).stdout.strip()

    def commit(self, branch: str, name: str) -> str:
        self.git("checkout", "-q", branch)
        (self.work / name).write_text(name, encoding="utf-8")
        self.git("add", name)
        self.git("commit", "-q", "-m", name)
        self.git("push", "-q", "origin", branch)
        return self.git("rev-parse", "HEAD")

    def run(self, *args) -> "Result":
        result = subprocess.run([sys.executable, str(SCRIPT), *args], cwd=self.work, env=ENV,
                                capture_output=True, text=True)
        return Result(result.stdout.strip().splitlines(), result.returncode)

    def verify(self, count="echo 1", checks="exit 0", since=None, minutes="5", wait="0") -> "Result":
        extra = [] if since is None else ["--since", str(since)]
        return self.run("verify", "--branch", "topic", "--base", "main", "--checks-count", count, "--checks", checks,
                        "--max-minutes", minutes, "--wait", wait, "--interval", "1", *extra)

    def merge(self, command, commit=None) -> "Result":
        return self.run("merge", "--branch", "topic", "--base", "main", "--commit", commit or self.head,
                        "--merge", command)


class Result:
    def __init__(self, lines, code):
        self.lines = lines
        self.code = code

    @property
    def outcome(self):
        return self.lines[0] if self.lines else None

    @property
    def text(self):
        return "\n".join(self.lines)


@pytest.fixture
def repo(tmp_path) -> Repo:
    return Repo(tmp_path)


def assert_outcome(result: Result, outcome: str, code: int = 0, contains: str = ""):
    assert (result.outcome, result.code) == (outcome, code), result.lines
    assert contains in result.text, result.lines


@pytest.mark.parametrize("arguments, outcome, code, contains", [
    pytest.param({}, "checks_passed", 0, "commit: ", id="passed"),
    pytest.param({"checks": "exit 1"}, "checks_failed", 0, "", id="failed"),
    pytest.param({"checks": "exit 8"}, "checks_pending", 0, "since: ", id="pending"),
    pytest.param({"checks": "exit 8", "wait": "2"}, "checks_pending", 0, "", id="pending, waiting"),
    pytest.param({"checks": "exit 8", "since": LONG_AGO}, "checks_timeout", 0, "", id="timeout"),
    pytest.param({"checks": "exit 1", "since": LONG_AGO}, "checks_failed", 0, "", id="failed after the time"),
    pytest.param({"count": "echo 0"}, "checks_pending", 0, "", id="no checks yet"),
    pytest.param({"count": "echo 0", "checks": "exit 1", "since": LONG_AGO}, "checks_passed", 0, "",
                 id="no checks"),
    pytest.param({"count": "exit 1"}, "error", 2, "", id="count fails"),
    pytest.param({"count": "echo x"}, "error", 2, "", id="count not a number"),
])
def test_verify(repo, arguments, outcome, code, contains):
    assert_outcome(repo.verify(**arguments), outcome, code, contains)


def test_verify_names_the_commit(repo):
    assert_outcome(repo.verify(), "checks_passed", contains=f"commit: {repo.head}")


def test_verify_behind(repo):
    repo.commit("main", "more")
    assert_outcome(repo.verify(), "behind")


def test_merge_behind(repo):
    repo.commit("main", "more")
    assert_outcome(repo.merge("exit 1"), "behind")


def test_merge_branch_moved(repo):
    old = repo.head
    repo.commit("topic", "more")
    assert_outcome(repo.merge("exit 1", old), "branch_moved")


def test_merge_refused(repo):
    assert_outcome(repo.merge("echo no; exit 1"), "refused", contains="no")


def test_merge_queued(repo):
    assert_outcome(repo.merge("exit 0"), "accepted", contains="entered: none")


def test_merge_refused_and_base_moved(repo):
    other = "git checkout -q main && git commit -q --allow-empty -m other && git push -q origin main; exit 1"
    assert_outcome(repo.merge(other), "behind", contains="other")


def test_merge_accepted(repo):
    assert_outcome(repo.merge(MERGE), "accepted", contains=f"entered: {repo.head}")


def test_merge_accepted_and_branch_deleted(repo):
    assert_outcome(repo.merge(MERGE + " && git push -q origin :topic"), "accepted", contains=repo.head)


def test_merge_accepted_after_another_commit(repo):
    result = repo.merge(MERGE_AFTER_OTHER)
    assert_outcome(result, "accepted")
    subjects = [line.split(" ", 2)[2] for line in result.lines if line.startswith("entered: ")]
    assert subjects == ["other", "ours"]
