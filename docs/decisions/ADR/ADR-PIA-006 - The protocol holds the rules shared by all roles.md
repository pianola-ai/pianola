# ADR-PIA-006 - The protocol holds the rules shared by all roles
- **Status:** Accepted
- **Date:** 2026-11-24
- **Relations:** none
- **See:** [README](../../../README.md)

## Context
The roles of [ADR-PIA-001](ADR-PIA-001%20-%20The%20roles%20of%20the%20factory.md) do not see each other's context: what one role needs from another has to be passed on explicitly. Some rules must therefore be understood in the same way by more than one role: what an issue state means, how a comment is written, what nobody may do. If each role definition held its own version of them, the roles would drift apart.

## Decision
The rules shared by all roles form the protocol, kept in the plugin's `protocol/` folder. A rule belongs to the protocol when more than one role must apply or interpret it in the same way. The role definitions hold only each role's own procedure, and refer to the protocol for everything shared. The format of the project file of [ADR-PIA-004](ADR-PIA-004%20-%20One%20project%20file%20holds%20everything%20that%20changes%20between%20projects.md) is part of the protocol, because every role reads it in the same way. The profiles of [ADR-PIA-005](ADR-PIA-005%20-%20Profiles%20give%20the%20defaults%20of%20each%20tracker%20and%20pull%20request%20host.md) are not: they belong to one tool, not to the roles.

## Consequences
- A rule that a second role starts to depend on moves from the role definition to the protocol.
- A change to the protocol affects all roles at once, and has to be checked against each of them.
- Nothing to change outside the register: the decision describes the current state.
