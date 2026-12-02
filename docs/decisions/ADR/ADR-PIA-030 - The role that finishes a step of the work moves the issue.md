# ADR-PIA-030 - The role that finishes a step of the work moves the issue
- **Status:** Accepted
- **Date:** 2026-12-02
- **Relations:** supersedes [ADR-PIA-018](ADR-PIA-018%20-%20The%20role%20that%20finishes%20a%20step%20of%20the%20work%20moves%20the%20issue.md)
- **See:** [README](../../../README.md)

## Context
[ADR-PIA-018](ADR-PIA-018%20-%20The%20role%20that%20finishes%20a%20step%20of%20the%20work%20moves%20the%20issue.md) gives the issue seven states and says which role moves it. It has the coordinator move the issue to `done`, which with [ADR-PIA-027](ADR-PIA-027%20-%20An%20issue%20manager%20follows%20each%20issue.md) is the issue manager's step, and it has no way out of `ready_to_merge` but the merge. Two cases need one:

- The base branch has moved on and bringing the branch up to date ([ADR-PIA-025](ADR-PIA-025%20-%20A%20branch%20is%20brought%20up%20to%20date%20by%20merging%20the%20base%20branch.md)) requires resolving conflicts. The result is code that nobody has reviewed, and `ready_to_merge` must always mean that the pull request is approved.
- The human wants to test a pull request that reached `ready_to_merge` without its test.

## Decision
The roles work with the same seven abstract states, mapped by each project to the statuses of its tracker with the keys `workflow.status.<state>` of the config file, each to a status of its own. An issue is moved by the role that finishes a step of the work, at the moment it finishes it:

| Transition | Set by | When |
|------------|--------|------|
| → `ready` | the human | when it creates the issue |
| → `ready` | the coordinator | when it creates the issue that fixes an environment problem |
| `ready` → `in_progress` | the developer | when it has checked that its workspace is ready and healthy |
| `changes_requested` → `in_progress` | the developer | when it starts the fixes |
| `in_progress` → `in_review` | the developer | when it has opened or updated the pull request |
| `in_review` → `changes_requested` | the reviewer | when it finds problems to fix |
| `in_review` → `human_review` | the reviewer | when the review is positive and the pull request needs the human |
| `in_review` → `ready_to_merge` | the reviewer | when the review is positive and the pull request does not need the human |
| `human_review` → `changes_requested` | the human | when its test finds a problem |
| `human_review` → `ready_to_merge` | the human | when its test passes |
| `ready_to_merge` → `human_review` | the human | when it wants to test the pull request before it is merged |
| `ready_to_merge` → `in_review` | the developer | when, bringing the branch up to date, it has resolved conflicts |
| `ready_to_merge` → `done` | the issue manager | after it has merged the pull request |

When the human asks the coordinator to make a transition, the transition is still the human's. No other transition is allowed. `ready_to_merge` always means that the pull request is approved and can be merged: the developer moves the issue out of it before pushing the resolved conflicts. The states are part of the protocol of [ADR-PIA-006](ADR-PIA-006%20-%20The%20protocol%20holds%20the%20rules%20shared%20by%20all%20roles.md).

## Consequences
- An issue in `in_progress`, `in_review` or `changes_requested` with nobody at work on it has stopped: the coordinator, which finds it from its state, launches an issue manager that resumes it.
- When the automated checks of a pull request in `ready_to_merge` fail, the issue stays there and the human is told: no transition covers it.
- The human can take back a pull request that is about to be merged by moving its issue. The move may arrive too late, when the merge has already started.
- The changes are part of PIA-17: `plugin/protocol/states.md`, `plugin/agents/issue-manager.md`, `plugin/agents/developer.md`, `plugin/skills/coordinate/SKILL.md`. No state is added or removed: projects keep their `workflow.status.<state>` keys, but their tracker must allow the new transitions.
