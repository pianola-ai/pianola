# ADR-SF-016 - The project configuration is a config file and a rules file
- **Status:** Accepted
- **Date:** 2026-11-24
- **Relations:** supersedes [ADR-SF-004](ADR-SF-004%20-%20One%20project%20file%20holds%20everything%20that%20changes%20between%20projects.md)
- **See:** [README](../../../README.md)

## Context
[ADR-SF-004](ADR-SF-004%20-%20One%20project%20file%20holds%20everything%20that%20changes%20between%20projects.md) put everything that changes from project to project in one markdown file, with values and commands in its YAML header and rules in words in its body. The header grew to some fifty keys. YAML inside a markdown file cannot be checked against a schema or by a linter, so a misspelled or outdated key is found only when a role trips over it, and the line between values and rules in words became blurred.

## Decision
The role definitions do not depend on any project. What changes from project to project is in two files, in the folder `.software-factory/` at the project root:

- **`config.yaml`:** values and commands, read by key in the form `section.key`. A value is a value or a command, never a rule in words. Every key is described in the schema `config.schema.json`, part of the protocol ([ADR-SF-006](ADR-SF-006%20-%20The%20protocol%20holds%20the%20rules%20shared%20by%20all%20roles.md)).
- **`rules.md`:** the project's rules in words, in a section "All agents", one section for each agent role and a section "Risk". Each role reads "All agents" and its own section.

Every role starts by reading the two files, and stops if one is missing. When `uv` is available, the coordinator validates `config.yaml` against the schema when it starts, and stops if it is not valid; without `uv` the file is not validated.

## Consequences
- The schema is the single place that lists every key: a new key the roles need is added to it.
- The factory requires no new tool: validation is available to whoever installs `uv`.
- A project that used the single file has to move to the two files before the factory runs on it again.
- Nothing to change outside the register: the decision describes the current state.
