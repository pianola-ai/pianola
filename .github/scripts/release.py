"""Prepares the release of the plugin from the section "Unreleased" of plugin/CHANGELOG.md.

It works out the new version from plugin/VERSION: a section "Upgrading" raises the minor number
while the version is 0.x and the major number after, anything else raises the patch number. It
renames "Unreleased" to the new version, leaves an empty "Unreleased" above it, writes the version
in plugin/VERSION and the notes of the release in the file given as argument. It prints the new
version, and "upgrading" on a second line when the version has a section "Upgrading".
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class ReleaseError(Exception):
    pass


def unreleased(changelog):
    match = re.search(r"^## Unreleased[ \t]*\n(.*?)(?=^## |\Z)", changelog, re.M | re.S)
    if not match or not match.group(1).strip():
        raise ReleaseError('plugin/CHANGELOG.md has no changes under "## Unreleased": there is nothing to release')
    return match


def bump(version, upgrading):
    major, minor, patch = (int(n) for n in version.split("."))
    if upgrading and major == 0:
        return f"0.{minor + 1}.0"
    if upgrading:
        return f"{major + 1}.0.0"
    return f"{major}.{minor}.{patch + 1}"


def prepare(root, notes_path):
    changelog_path = root / "plugin" / "CHANGELOG.md"
    version_path = root / "plugin" / "VERSION"
    changelog = changelog_path.read_text(encoding="utf-8")
    match = unreleased(changelog)
    notes = match.group(1).strip() + "\n"
    upgrading = re.search(r"^### Upgrading\b", notes, re.M) is not None
    version = bump(version_path.read_text(encoding="utf-8").strip(), upgrading)
    released = f"## Unreleased\n\n## {version}\n" + match.group(1)
    changelog_path.write_text(changelog[: match.start()] + released + changelog[match.end():], encoding="utf-8")
    version_path.write_text(version + "\n", encoding="utf-8")
    if upgrading:
        notes = (
            "> This version changes something that the projects set up with an earlier version must follow: "
            "run the setup again in each project, which applies the section Upgrading below.\n\n" + notes
        )
    Path(notes_path).write_text(notes, encoding="utf-8")
    return version, upgrading


def main(argv):
    try:
        version, upgrading = prepare(ROOT, argv[1])
    except ReleaseError as error:
        print(error, file=sys.stderr)
        return 1
    print(version)
    if upgrading:
        print("upgrading")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
