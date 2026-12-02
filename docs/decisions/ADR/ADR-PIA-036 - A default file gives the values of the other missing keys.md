# ADR-PIA-036 - A default file gives the values of the other missing keys
- **Status:** Accepted
- **Date:** 2026-12-02
- **Relations:** none
- **See:** [README](../../../README.md)

## Context
A missing key of the sections `tracker` and `git_host` takes the default of its profile ([ADR-PIA-005](ADR-PIA-005%20-%20Profiles%20give%20the%20defaults%20of%20each%20tracker%20and%20pull%20request%20host.md)). Other keys have a default that does not depend on the tracker or the host, such as the limit of parallel issues. Written in each role that uses the key, a default has several copies that can diverge, and the role definitions hold values that belong to the configuration ([ADR-PIA-016](ADR-PIA-016%20-%20The%20project%20configuration%20is%20a%20config%20file%20and%20a%20rules%20file.md)).

## Decision
The plugin has one file, `protocol/config.default.yaml`, with the defaults of the keys that belong to no profile. Every role reads it together with the profiles, and a key that the config file does not set takes its value from there. The definitions of the roles, the protocol and the schema hold no default values.

A project is not asked to set those keys, because they have a reasonable value for most projects, and the validation script does not resolve them, because it is optional.

## Consequences
- A default changes in one place.
- The defaults are in two forms, the tables of the profiles and the default file: PIA-31 reconsiders how they are organized.
- The example config file holds values too, which are never defaults.
- The changes are part of PIA-17: `plugin/protocol/config.default.yaml`, `plugin/protocol/project-file.md`, `plugin/protocol/config.schema.json`, `plugin/agents/issue-manager.md`, `plugin/skills/coordinate/SKILL.md`, `plugin/skills/setup/SKILL.md`, `plugin/protocol/risk.md`, `checks/config-default.py`.
