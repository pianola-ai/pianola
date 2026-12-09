import importlib.util
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[2] / ".github" / "scripts" / "release.py"
spec = importlib.util.spec_from_file_location("release_script", SCRIPT)
release = importlib.util.module_from_spec(spec)
spec.loader.exec_module(release)

HEAD = "# Changelog\nIntro.\n\n"
OLD = "## 0.1.0\n### Added\n- Old.\n"


def project(tmp_path, version, unreleased):
    (tmp_path / "plugin").mkdir()
    (tmp_path / "plugin" / "VERSION").write_text(version + "\n")
    (tmp_path / "plugin" / "CHANGELOG.md").write_text(HEAD + "## Unreleased\n" + unreleased + "\n" + OLD)
    return tmp_path


@pytest.mark.parametrize(
    "version, upgrading, expected",
    [("0.1.0", False, "0.1.1"), ("0.1.3", True, "0.2.0"), ("1.2.3", True, "2.0.0"), ("1.2.3", False, "1.2.4"), ("0.0.0", True, "0.1.0")],
)
def test_bump(version, upgrading, expected):
    assert release.bump(version, upgrading) == expected


def test_patch_release(tmp_path):
    root = project(tmp_path, "0.1.0", "### Fixed\n- A fix.\n")
    notes = tmp_path / "notes.md"
    assert release.prepare(root, notes) == ("0.1.1", False)
    assert (root / "plugin" / "VERSION").read_text() == "0.1.1\n"
    changelog = (root / "plugin" / "CHANGELOG.md").read_text()
    assert changelog == HEAD + "## Unreleased\n\n## 0.1.1\n### Fixed\n- A fix.\n\n" + OLD
    assert notes.read_text() == "### Fixed\n- A fix.\n"


def test_upgrading_release_warns_in_the_notes(tmp_path):
    root = project(tmp_path, "0.1.0", "### Upgrading\n#### A change\n- **What changes:** x.\n")
    notes = tmp_path / "notes.md"
    assert release.prepare(root, notes) == ("0.2.0", True)
    assert notes.read_text().startswith("> This version changes something")


def test_nothing_to_release(tmp_path):
    root = project(tmp_path, "0.1.0", "")
    with pytest.raises(release.ReleaseError):
        release.prepare(root, tmp_path / "notes.md")
    assert (root / "plugin" / "VERSION").read_text() == "0.1.0\n"
