# /// script
# requires-python = ">=3.9"
# ///
"""The mechanical steps of the merge turn. It needs only Python and git. Run it in the repository.

    merge-turn.py verify --branch B --base M --checks-count CMD --checks CMD
                         --max-minutes N [--since T] [--wait S]
    merge-turn.py merge --branch B --base M --commit HASH --merge CMD

The commands are the ones of the config file with their placeholders filled in. The first line
printed is the outcome, the next ones are its details.

verify: behind          the remote branch does not contain the remote base branch
        checks_pending  not finished yet: call again, with --since set to the value printed
        checks_timeout  not finished after --max-minutes
        checks_failed
        checks_passed   also when there are no checks
merge:  behind          the base branch moved, and the merge was not tried or failed
        branch_moved    the remote branch is no longer at --commit, nothing was merged
        refused         the merge command failed
        accepted        the merge command succeeded; the commits that entered the base branch
                        follow, oldest first: none when the host queued the pull request
both:   error           the outcome could not be worked out

Exits with 0 for every outcome except error, for which it exits with 2.
"""
import argparse
import subprocess
import sys
import time

PENDING = 8  # exit code of git_host.pr.checks while the checks are not finished
NO_CHECKS_GRACE = 60  # seconds: the checks of a new commit may take a moment to appear


class ScriptError(Exception):
    pass


def git(*args: str) -> str:
    result = subprocess.run(["git", *args], capture_output=True, text=True)
    if result.returncode != 0:
        raise ScriptError(f"git {' '.join(args)}: {result.stderr.strip()}")
    return result.stdout.strip()


def shell(command: str):
    """The exit code, the standard output alone, and the whole output of a command."""
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    return result.returncode, result.stdout.strip(), (result.stdout + result.stderr).strip()


def fetch(branch: str, base: str):
    """The commits of the remote branch and of the remote base branch."""
    git("fetch", "--quiet", "origin")
    return tuple(git("rev-parse", "--verify", f"refs/remotes/origin/{name}^{{commit}}") for name in (branch, base))


def contains(head: str, base: str) -> bool:
    result = subprocess.run(["git", "merge-base", "--is-ancestor", base, head], capture_output=True, text=True)
    if result.returncode > 1:
        raise ScriptError(f"git merge-base: {result.stderr.strip()}")
    return result.returncode == 0


def checks(args, elapsed: float):
    code, number, text = shell(args.checks_count)
    if code != 0 or not number.isdigit():
        raise ScriptError(f"the command that counts the checks: {text}")
    if int(number) == 0:
        return ("checks_passed" if elapsed >= NO_CHECKS_GRACE else "checks_pending"), "no checks"
    code, _, text = shell(args.checks)
    return {0: "checks_passed", PENDING: "checks_pending"}.get(code, "checks_failed"), text


def verify(args):
    since = args.since if args.since is not None else int(time.time())
    stop = time.time() + args.wait
    while True:
        head, base = fetch(args.branch, args.base)
        if not contains(head, base):
            return ["behind"]
        outcome, text = checks(args, time.time() - since)
        # The branch may have moved while its checks were being read.
        if fetch(args.branch, args.base)[0] != head:
            outcome = "checks_pending"
        if outcome == "checks_pending" and time.time() - since >= args.max_minutes * 60:
            outcome = "checks_timeout"
        if outcome != "checks_pending" or time.time() + args.interval > stop:
            return [outcome, f"commit: {head}", f"since: {since}", text]
        time.sleep(args.interval)


def merge(args):
    head, base = fetch(args.branch, args.base)
    if head != args.commit:
        return ["branch_moved", f"commit: {head}"]
    if not contains(head, base):
        return ["behind"]
    code, _, text = shell(args.merge)
    # The merge may delete the remote branch: only the base branch is read from here on.
    git("fetch", "--quiet", "origin")
    after = git("rev-parse", "--verify", f"refs/remotes/origin/{args.base}^{{commit}}")
    entered = git("log", "--first-parent", "--reverse", "--format=entered: %H %s", f"{base}..{after}")
    outcome = "accepted" if code == 0 else "refused" if contains(head, after) else "behind"
    return [
        outcome,
        f"base before: {base}",
        entered or "entered: none",
        text,
    ]


def main() -> int:
    parser = argparse.ArgumentParser(description="The mechanical steps of the merge turn.")
    steps = parser.add_subparsers(dest="step", required=True)
    for name in ("verify", "merge"):
        step = steps.add_parser(name)
        step.add_argument("--branch", required=True)
        step.add_argument("--base", required=True)
        if name == "verify":
            step.add_argument("--checks-count", required=True)
            step.add_argument("--checks", required=True)
            step.add_argument("--max-minutes", type=float, required=True)
            step.add_argument("--since", type=int)
            step.add_argument("--wait", type=float, default=100)
            step.add_argument("--interval", type=float, default=20)
        else:
            step.add_argument("--commit", required=True)
            step.add_argument("--merge", required=True)
    args = parser.parse_args()
    try:
        lines = {"verify": verify, "merge": merge}[args.step](args)
    except ScriptError as error:
        print(f"error\n{error}")
        return 2
    print("\n".join(line for line in lines if line))
    return 0


if __name__ == "__main__":
    sys.exit(main())
