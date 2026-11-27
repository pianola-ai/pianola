# ADR-PIA-009 - Roles communicate through typed comments and short reports
- **Status:** Accepted
- **Date:** 2026-11-24
- **Relations:** none
- **See:** [README](../../../README.md)

## Context
The roles do not see each other's context ([ADR-PIA-001](ADR-PIA-001%20-%20The%20roles%20of%20the%20factory.md)), and the state of the work lives in the tracker and on the pull requests ([ADR-PIA-008](ADR-PIA-008%20-%20The%20tracker%20and%20the%20pull%20requests%20hold%20the%20state%20of%20the%20work.md)). The coordinator also learns when an agent ends, from its final message. The plugin does not decide which accounts the agents use: they may all share one, so the account alone cannot say which role wrote a comment.

## Decision
The roles communicate in two ways, both part of the protocol ([ADR-PIA-006](ADR-PIA-006%20-%20The%20protocol%20holds%20the%20rules%20shared%20by%20all%20roles.md)):

- **Comments** in the issue and in the pull request. Every comment starts with its author and its type, as in `[Developer] PR in review: ...`, and the protocol fixes the types, who writes each one and where. The technical detail goes in the pull request; the issue gets one short line for each step, with a link. The author, the type and the outcomes the coordinator reads are always in English; the free text follows the language of the project.
- **Final reports:** the last message of an agent, read by the coordinator and not by the human. It is short and points to the comments, where the detail lives. A decision that belongs to the human is marked by `DECISION NEEDED:` on its first line.

The coordinator does not take a report as proof: it checks the facts in the tracker and on the pull request before going on.

## Consequences
- The history of an issue can be read from its comments, and each comment says which role wrote it.
- Nothing to change outside the register: the decision describes the current state.
