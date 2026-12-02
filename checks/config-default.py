# /// script
# requires-python = ">=3.9"
# dependencies = ["pyyaml>=6", "jsonschema>=4.18"]
# ///
"""Check that every key of plugin/protocol/config.default.yaml exists in
plugin/protocol/config.schema.json, is not required, and has a valid value, and that the schema
holds no defaults of its own."""
import json
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

PLUGIN = Path(__file__).resolve().parent.parent / "plugin"
SCHEMA = PLUGIN / "protocol" / "config.schema.json"
DEFAULTS = PLUGIN / "protocol" / "config.default.yaml"


def check_defaults(values: dict, schema: dict, prefix: str = "") -> list:
    problems = []
    for name, value in values.items():
        path = f"{prefix}{name}"
        sub = schema.get("properties", {}).get(name)
        if sub is None:
            problems.append(f"{path}: not a key of the schema")
        elif "properties" in sub:
            if isinstance(value, dict):
                problems += check_defaults(value, sub, path + ".")
            else:
                problems.append(f"{path}: must be a mapping")
        else:
            if name in schema.get("required", []):
                problems.append(f"{path}: required by the schema, so its default never applies")
            problems += [f"{path}: {error.message}" for error in Draft202012Validator(sub).iter_errors(value)]
    return problems


def schema_defaults(schema: dict, prefix: str = "") -> list:
    problems = []
    for name, sub in schema.get("properties", {}).items():
        if "default" in sub:
            problems.append(f"{prefix}{name}: its default belongs to {DEFAULTS.name}, not to the schema")
        problems += schema_defaults(sub, f"{prefix}{name}.")
    return problems


def main() -> int:
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    defaults = yaml.safe_load(DEFAULTS.read_text(encoding="utf-8"))
    problems = check_defaults(defaults, schema) + schema_defaults(schema)
    for problem in problems:
        print(problem)
    if problems:
        return 1
    print(f"{DEFAULTS.relative_to(PLUGIN.parent)}: valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
