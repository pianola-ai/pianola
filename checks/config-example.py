# /// script
# requires-python = ">=3.9"
# dependencies = ["pyyaml>=6", "jsonschema>=4.18"]
# ///
"""Check that plugin/examples/config.yaml is valid against plugin/protocol/config.schema.json
and that it sets every key of the schema, so that the example stays complete when the schema
gains a key."""
import json
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

PLUGIN = Path(__file__).resolve().parent.parent / "plugin"
SCHEMA = PLUGIN / "protocol" / "config.schema.json"
EXAMPLE = PLUGIN / "examples" / "config.yaml"


def leaf_keys(schema: dict, prefix: str = "") -> list:
    """The dotted paths of the keys of the schema that hold a value, not a mapping."""
    keys = []
    for name, sub in schema.get("properties", {}).items():
        path = f"{prefix}{name}"
        if "properties" in sub:
            keys += leaf_keys(sub, path + ".")
        else:
            keys.append(path)
    return keys


def has_key(config, path: str) -> bool:
    for part in path.split("."):
        if not isinstance(config, dict) or part not in config:
            return False
        config = config[part]
    return True


def main() -> int:
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    config = yaml.safe_load(EXAMPLE.read_text(encoding="utf-8"))
    problems = []
    for error in Draft202012Validator(schema).iter_errors(config):
        where = ".".join(str(part) for part in error.absolute_path) or "(top level)"
        problems.append(f"{where}: {error.message}")
    keys = leaf_keys(schema)
    problems += [f"{key}: missing from the example" for key in keys if not has_key(config, key)]
    for problem in problems:
        print(problem)
    if problems:
        return 1
    print(f"{EXAMPLE.relative_to(PLUGIN.parent)}: valid, all {len(keys)} keys of the schema set")
    return 0


if __name__ == "__main__":
    sys.exit(main())
