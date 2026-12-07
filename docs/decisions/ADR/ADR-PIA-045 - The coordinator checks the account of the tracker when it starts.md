# ADR-PIA-045 - The coordinator checks the account of the tracker when it starts
- **Status:** Accepted
- **Date:** 2026-12-07
- **Relations:** none

## Context
The credentials of [ADR-PIA-042](ADR-PIA-042%20-%20The%20credentials%20of%20the%20tracker%20are%20local%20to%20each%20developer.md) can expire, change, or be replaced by an environment variable. A valid account that is not the expected one raises no error: the work would go on with the wrong account.

## Decision
When it starts, the coordinator runs `tracker.identity` and tells the human which account the roles act as. If the command fails, it stops before launching anything.

## Consequences
- New key of the config file: `tracker.identity`, with a default in both tracker profiles.
- The setup checks the account with the same command, and the human confirms it.
