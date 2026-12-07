# ADR-PIA-044 - Commands reach the plugin folder and the values of the config file
- **Status:** Accepted
- **Date:** 2026-12-07
- **Relations:** none

## Context
A command of the config file or of a profile is run as written, with the placeholders of `protocol/project-file.md` filled in ([ADR-PIA-005](ADR-PIA-005%20-%20Profiles%20give%20the%20defaults%20of%20each%20tracker%20and%20pull%20request%20host.md)). A profile whose commands call a script of the plugin needs its folder, which changes with each installed version, and the script cannot read the YAML of the config file with the standard library alone.

## Decision
Two placeholders: `{plugin}`, the plugin folder, and `{config:<key>}`, the value of a key of the config file, empty when the key has no value.

## Consequences
- The commands of the Jira profile start with `python3 {plugin}/scripts/jira --site "{config:tracker.site}" --cloud-id "{config:tracker.cloud_id}"`.
- A project can still replace any command with its own.
