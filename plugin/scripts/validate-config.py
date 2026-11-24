# /// script
# requires-python = ">=3.9"
# dependencies = ["pyyaml>=6", "jsonschema>=4.18"]
# ///
"""Validate a Software Factory config file against protocol/config.schema.json.

Run it with uv, which brings its own Python and dependencies:

    uv run <plugin folder>/scripts/validate-config.py .software-factory/config.yaml

Exits with 0 when the file is valid, 1 when it is not, 2 when it cannot be read.
"""
import json
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

SCHEMA = Path(__file__).resolve().parent.parent / "protocol" / "config.schema.json"


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: validate-config.py <config.yaml>", file=sys.stderr)
        return 2
    path = Path(sys.argv[1])
    try:
        config = yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError) as error:
        print(f"cannot read {path}: {error}", file=sys.stderr)
        return 2
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    errors = sorted(Draft202012Validator(schema).iter_errors(config), key=lambda e: list(e.absolute_path))
    for error in errors:
        where = ".".join(str(part) for part in error.absolute_path) or "(top level)"
        print(f"{where}: {error.message}")
    if errors:
        return 1
    print(f"{path}: valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
