# ADR-PIA-002 - The coordinator runs in the human's session
- **Status:** Accepted
- **Date:** 2026-11-24
- **Relations:** none
- **See:** [README](../../../README.md)

## Context
The coordinator, defined in [ADR-PIA-001](ADR-PIA-001%20-%20The%20roles%20of%20the%20factory.md), talks to the human: it reports where the work stands, brings the pull requests that wait for the human and asks the decisions that belong to the human. It is also the one that the developers and the reviewers wake up when they end.

## Decision
The coordinator is a skill that the human loads in their own session. It is not an agent, and no other context runs it.

## Consequences
- The human starts the work by invoking the skill, and the conversation with the coordinator is the human's session.
- The coordinator's context is the human's session: it grows with the work, and the coordinator reads the state again from its sources instead of relying on what it remembers.
- Nothing to change outside the register: the decision describes the current state.
