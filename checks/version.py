"""Checks that plugin/VERSION is the version of the first released section of plugin/CHANGELOG.md,
or 0.0.0 before the first release.

With an argument, a tag such as v0.1.0, it also checks that the tag names the same version:
the release workflow runs it so with the tag it was started by.
"""

import re
import sys
from pathlib import Path

PLUGIN = Path(__file__).resolve().parents[1] / "plugin"


def main(argv):
    version = (PLUGIN / "VERSION").read_text(encoding="utf-8").strip()
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version):
        print(f"plugin/VERSION is not a version MAJOR.MINOR.PATCH: {version!r}")
        return 1
    headings = re.findall(r"^## (.+)$", (PLUGIN / "CHANGELOG.md").read_text(encoding="utf-8"), re.M)
    released = [h.strip() for h in headings if h.strip() != "Unreleased"]
    if not released and version == "0.0.0":
        return 0
    if not released or released[0] != version:
        print(f"plugin/VERSION is {version}, the latest version of plugin/CHANGELOG.md is {released[0] if released else 'missing'}")
        return 1
    if len(argv) > 1 and argv[1] != f"v{version}":
        print(f"the tag {argv[1]} does not match plugin/VERSION {version}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
