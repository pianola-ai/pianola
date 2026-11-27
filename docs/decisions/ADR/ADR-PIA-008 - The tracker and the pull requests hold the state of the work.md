# ADR-PIA-008 - The tracker and the pull requests hold the state of the work
- **Status:** Accepted
- **Date:** 2026-11-24
- **Relations:** none
- **See:** [README](../../../README.md)

## Context
The coordinator runs in the human's session, whose context grows with the work and can be paused and resumed, as in [ADR-PIA-002](ADR-PIA-002%20-%20The%20coordinator%20runs%20in%20the%20human%27s%20session.md). The developers and the reviewers start from a short assignment and see no other context, as in [ADR-PIA-001](ADR-PIA-001%20-%20The%20roles%20of%20the%20factory.md) and [ADR-PIA-003](ADR-PIA-003%20-%20Developer%20and%20reviewer%20are%20subagents%20defined%20by%20the%20plugin.md). None of them can rely on a memory of the work that is complete and up to date.

## Decision
The state of the work lives in the tracker and on the pull requests: the issues with their states, dependencies, labels and comments, and the pull requests with their comments and automated checks. Every role reads it from there each time it needs it, and does not rely on what it remembers. The state of an issue says where it stands now; its comments tell how it got there.

## Consequences
- Whatever a role must leave to the others is written in the tracker or on the pull request, not kept in its own context.
- The work can be stopped and resumed, by the same session or another one, from the tracker and the pull requests alone.
- Where an issue stands can be read from the tracker because each state of [ADR-PIA-007](ADR-PIA-007%20-%20Abstract%20issue%20states%20mapped%20to%20the%20tracker.md) has a tracker status of its own.
- Nothing to change outside the register: the decision describes the current state.
