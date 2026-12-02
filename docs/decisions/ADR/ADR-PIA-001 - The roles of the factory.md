# ADR-PIA-001 - The roles of the factory
- **Status:** Superseded by [ADR-PIA-027](ADR-PIA-027%20-%20An%20issue%20manager%20follows%20each%20issue.md)
- **Date:** 2026-11-24
- **Relations:** none
- **See:** [README](../../../README.md)

## Context
The factory takes an issue from ready to merged. The work has four kinds of activity: deciding what to start and following its progress, writing the change, checking it, and taking the decisions that belong to a person. If the same context writes and checks a change, the check shares the reasoning that produced the change and tends to confirm it.

## Decision
The work is split into four roles. Three of them are agents, each in its own context:

- **Coordinator:** chooses which ready issues to start, launches the other two agent roles, checks their reports against the facts and brings the pull requests to the human. It does not write production code and does not review code.
- **Developer:** takes one issue to a pull request with tests, addresses the review, and cleans up its workspace after the merge.
- **Reviewer:** checks a pull request against its issue and the project's rules, writes its report on the pull request, and sets the state of the issue.

The fourth role is the human, a person. The human answers the decisions the agents bring, tests and merges the pull requests that need a person, and is the only one who can approve what the agents may not do alone. The factory calls this role the human, and not the user, because in the software it builds the user is whoever uses that software.

## Consequences
- Each agent role has its own definition file.
- No agent sees the context of another: whatever one role needs from another has to be passed on explicitly.
- Nothing to change outside the register: the decision describes the current state.
