# /// script
# requires-python = ">=3.9"
# ///
"""Validate the plugin folder with Claude Code's own validator: claude plugin validate plugin/."""
import shutil
import subprocess
import sys
from pathlib import Path

PLUGIN = Path(__file__).resolve().parent.parent / "plugin"


def main() -> int:
    if shutil.which("claude") is None:
        print("claude is not installed: cannot validate the plugin")
        return 1
    return subprocess.run(["claude", "plugin", "validate", str(PLUGIN)]).returncode


if __name__ == "__main__":
    sys.exit(main())
