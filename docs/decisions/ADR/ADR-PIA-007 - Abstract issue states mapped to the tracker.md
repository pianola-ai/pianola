# ADR-PIA-007 - Abstract issue states mapped to the tracker
- **Status:** Superseded by [ADR-PIA-018](ADR-PIA-018%20-%20The%20role%20that%20finishes%20a%20step%20of%20the%20work%20moves%20the%20issue.md)
- **Date:** 2026-11-24
- **Relations:** none
- **See:** [README](../../../README.md)

## Context
The coordinator of [ADR-PIA-001](ADR-PIA-001%20-%20The%20roles%20of%20the%20factory.md) decides what to do with an issue from where it stands, and the other roles move the issue forward as they finish their part. Every tracker has its own statuses, with its own names and its own number of steps, and the roles must not depend on them, as [ADR-PIA-004](ADR-PIA-004%20-%20One%20project%20file%20holds%20everything%20that%20changes%20between%20projects.md) requires.

## Decision
The roles work with seven abstract states of an issue, each set by a precise role. The states are part of the protocol of [ADR-PIA-006](ADR-PIA-006%20-%20The%20protocol%20holds%20the%20rules%20shared%20by%20all%20roles.md), because every role reads them and some roles set them:

| State | Meaning | Set by |
|-------|---------|--------|
| `ready` | the issue can be started | the project |
| `in_progress` | a developer is working on it | the coordinator |
| `in_review` | the pull request waits for the reviewer | the developer |
| `changes_requested` | the reviewer found problems to fix | the reviewer |
| `human_review` | the review is positive and the pull request waits for the human | the reviewer |
| `ready_to_merge` | the review is positive and the pull request can be merged without the human | the reviewer |
| `done` | the pull request is merged | the coordinator |

Each project maps them to the statuses of its tracker with the keys `workflow.status.<state>` of the project file. Each state is mapped to a tracker status of its own.

## Consequences
- The roles move an issue only by abstract state, and the project file translates it into a status of its tracker.
- Adopting the factory may require adding statuses to the tracker of a project, one for each state it does not have.
- Nothing to change outside the register: the decision describes the current state.
