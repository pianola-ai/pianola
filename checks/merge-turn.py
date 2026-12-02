# /// script
# requires-python = ">=3.9"
# ///
"""Check the outcomes of plugin/scripts/merge-turn.py on a temporary repository."""
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "plugin" / "scripts" / "merge-turn.py"
ENV = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.invalid",
       "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.invalid",
       "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1"}


class Repo:
    def __init__(self, folder: str):
        self.root = Path(folder)
        self.work = self.root / "work"
        self.git("init", "-q", "--bare", "-b", "main", str(self.root / "origin.git"), cwd=self.root)
        self.git("clone", "-q", str(self.root / "origin.git"), str(self.work), cwd=self.root)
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

    def run(self, *args):
        result = subprocess.run([sys.executable, str(SCRIPT), *args], cwd=self.work, env=ENV,
                                capture_output=True, text=True)
        return result.stdout.strip().splitlines(), result.returncode

    def verify(self, count="echo 1", checks="exit 0", since=None, minutes="5", wait="0"):
        extra = [] if since is None else ["--since", str(since)]
        return self.run("verify", "--branch", "topic", "--base", "main", "--checks-count", count, "--checks", checks,
                        "--max-minutes", minutes, "--wait", wait, "--interval", "1", *extra)

    def merge(self, command, commit=None):
        return self.run("merge", "--branch", "topic", "--base", "main", "--commit", commit or self.head,
                        "--merge", command)


MERGE = "git push -q origin topic:main"
MERGE_AFTER_OTHER = (
    "git checkout -q main && git commit -q --allow-empty -m other && git merge -q --no-ff -m ours topic"
    " && git push -q origin main"
)


def main() -> int:
    long_ago = int(time.time()) - 3600
    problems = []

    def expect(name, result, outcome, code=0, contains=""):
        lines, got = result
        if not lines or lines[0] != outcome or got != code or contains not in "\n".join(lines):
            problems.append(f"{name}: expected {outcome!r} ({code}) {contains!r}, got {lines} ({got})")

    def repo_case(function):
        with tempfile.TemporaryDirectory() as folder:
            function(Repo(folder))

    def verifying(r):
        expect("passed", r.verify(), "checks_passed", contains=f"commit: {r.head}")
        expect("failed", r.verify(checks="exit 1"), "checks_failed")
        expect("pending", r.verify(checks="exit 8"), "checks_pending", contains="since: ")
        expect("pending, waiting", r.verify(checks="exit 8", wait="2"), "checks_pending")
        expect("timeout", r.verify(checks="exit 8", since=long_ago), "checks_timeout")
        expect("failed after the time", r.verify(checks="exit 1", since=long_ago), "checks_failed")
        expect("no checks yet", r.verify(count="echo 0"), "checks_pending")
        expect("no checks", r.verify(count="echo 0", checks="exit 1", since=long_ago), "checks_passed")
        expect("count fails", r.verify(count="exit 1"), "error", 2)
        expect("count not a number", r.verify(count="echo x"), "error", 2)
        r.commit("main", "more")
        expect("verify behind", r.verify(), "behind")

    def behind(r):
        r.commit("main", "more")
        expect("merge behind", r.merge("exit 1"), "behind")

    def moved(r):
        old = r.head
        r.commit("topic", "more")
        expect("branch moved", r.merge("exit 1", old), "branch_moved")

    def refused(r):
        expect("refused", r.merge("echo no; exit 1"), "refused", contains="no")
        expect("queued", r.merge("exit 0"), "accepted", contains="entered: none")

    def accepted(r):
        expect("accepted", r.merge(MERGE), "accepted", contains=f"entered: {r.head}")

    def accepted_branch_deleted(r):
        expect("branch deleted", r.merge(MERGE + " && git push -q origin :topic"), "accepted", contains=r.head)

    def other_first(r):
        lines, _ = result = r.merge(MERGE_AFTER_OTHER)
        expect("another commit first", result, "accepted")
        subjects = [line.split(" ", 2)[2] for line in lines if line.startswith("entered: ")]
        if subjects != ["other", "ours"]:
            problems.append(f"another commit first: entered {subjects}")

    def refused_moved(r):
        other = "git checkout -q main && git commit -q --allow-empty -m other && git push -q origin main; exit 1"
        expect("refused, base moved", r.merge(other), "behind", contains="other")

    cases = (verifying, refused_moved, behind, moved, refused, accepted, accepted_branch_deleted, other_first)
    for case in cases:
        repo_case(case)
    for problem in problems:
        print(problem)
    if problems:
        return 1
    print(f"{SCRIPT.name}: all outcomes as expected")
    return 0


if __name__ == "__main__":
    sys.exit(main())
