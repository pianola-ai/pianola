# /// script
# requires-python = ">=3.9"
# ///
"""Run every check of this folder before releasing the plugin.

    uv run checks/run-all.py

Each other .py file of checks/ is a check: it is run with uv from the root of the
repository and passes when it exits with 0. Exits with 0 only when every check passes.
A new check is a new file: this runner does not change.
"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent


def main() -> int:
    checks = sorted(p for p in HERE.glob("*.py") if p.name != Path(__file__).name)
    failed = []
    for check in checks:
        print(f"== {check.name}", flush=True)
        if subprocess.run(["uv", "run", "--quiet", str(check)], cwd=ROOT).returncode != 0:
            failed.append(check.name)
    print()
    if failed:
        print("failed: " + ", ".join(failed))
        return 1
    print(f"all {len(checks)} checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
