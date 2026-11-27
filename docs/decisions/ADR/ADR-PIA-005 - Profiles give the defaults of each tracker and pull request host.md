# ADR-PIA-005 - Profiles give the defaults of each tracker and pull request host
- **Status:** Accepted
- **Date:** 2026-11-24
- **Relations:** none
- **See:** [README](../../../README.md)

## Context
The project file of [ADR-PIA-004](ADR-PIA-004%20-%20One%20project%20file%20holds%20everything%20that%20changes%20between%20projects.md) holds the commands that read and write the tracker and the pull requests. Projects that use the same tracker or the same pull request host would repeat the same commands, and the same rules on how text is written there.

## Decision
For each tracker and each pull request host it supports, the plugin has a profile: `trackers/<kind>.md` and `pull_requests/<kind>.md`. A profile holds the default commands for the keys `tracker.*` or `pull_request.*`, and the rules on how comments and descriptions are written in that place. The project chooses its profiles with `tracker.kind` and `pull_request.kind`. A key the project file does not set takes the default of its profile; a key with no value in either place stops the role that needs it.

## Consequences
- A project that uses a supported tracker and host sets only what differs from the defaults.
- Supporting a new tracker or host means adding a profile, without changing the roles.
- Nothing to change outside the register: the decision describes the current state.
