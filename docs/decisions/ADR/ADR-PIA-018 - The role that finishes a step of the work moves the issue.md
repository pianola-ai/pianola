# ADR-PIA-018 - The role that finishes a step of the work moves the issue
- **Status:** Superseded by [ADR-PIA-030](ADR-PIA-030%20-%20The%20role%20that%20finishes%20a%20step%20of%20the%20work%20moves%20the%20issue.md)
- **Date:** 2026-11-25
- **Relations:** supersedes [ADR-PIA-007](ADR-PIA-007%20-%20Abstract%20issue%20states%20mapped%20to%20the%20tracker.md)
- **See:** [README](../../../README.md)

## Context
[ADR-PIA-007](ADR-PIA-007%20-%20Abstract%20issue%20states%20mapped%20to%20the%20tracker.md) gives the issue seven abstract states, each set by a precise role, and has the coordinator set `in_progress` when it launches the developer. A developer can stop before starting the work, for example with `DECISION NEEDED:` ([ADR-PIA-014](ADR-PIA-014%20-%20A%20problem%20that%20prevents%20the%20work%20from%20starting%20goes%20to%20whoever%20can%20fix%20it.md)): the issue then stays `in_progress` while nobody works on it. During the fixes after a review the issue stays `changes_requested`, so the state does not tell whether a developer is working on them. A pull request in `human_review` can leave that state only by being merged: nothing says where it goes when the human's test finds a problem.

## Decision
The roles work with the same seven abstract states, mapped by each project to the statuses of its tracker with the keys `workflow.status.<state>` of the project file, each to a status of its own. An issue is moved by the role that finishes a step of the work, at the moment it finishes it:

| Transition | Set by | When |
|------------|--------|------|
| → `ready` | the human | when it creates the issue |
| `ready` → `in_progress` | the developer | when it has checked that its workspace is ready and healthy |
| `changes_requested` → `in_progress` | the developer | when it starts the fixes |
| `in_progress` → `in_review` | the developer | when it has opened or updated the pull request |
| `in_review` → `changes_requested` | the reviewer | when it finds problems to fix |
| `in_review` → `human_review` | the reviewer | when the review is positive and the pull request needs the human |
| `in_review` → `ready_to_merge` | the reviewer | when the review is positive and the pull request does not need the human |
| `human_review` → `changes_requested` | the human | when its test finds a problem |
| `human_review` → `ready_to_merge` | the human | when its test passes |
| `ready_to_merge` → `done` | the coordinator | after it has merged the pull request |

When the human asks the coordinator to make a transition, the transition is still the human's. No other transition is allowed. `ready_to_merge` always means that the pull request is approved and can be merged. The states are part of the protocol of [ADR-PIA-006](ADR-PIA-006%20-%20The%20protocol%20holds%20the%20rules%20shared%20by%20all%20roles.md).

## Consequences
- An issue in `in_progress` has a developer that has started the work. A developer that stops after starting still leaves it there with nobody working on it: accepted for now.
- `done` is reached only from `ready_to_merge`: a high-risk pull request approved by the human also goes through it.
- When the automated checks of a pull request in `ready_to_merge` fail, the issue stays there: no transition covers it.
- The way the human describes the problems found in its test, so that the developer can fix them, is not decided yet.
- Code to change, by whoever implements the decision: `plugin/protocol/states.md` (table of the states), `plugin/agents/developer.md` (moves to `in_progress`, also from `changes_requested`), `plugin/skills/coordinate/SKILL.md` (no longer moves to `in_progress`, moves to `done` only from `ready_to_merge`, follows the human's transitions out of `human_review`).
- Projects already using the plugin keep their `workflow.status.<state>` keys: no state is added or removed.
