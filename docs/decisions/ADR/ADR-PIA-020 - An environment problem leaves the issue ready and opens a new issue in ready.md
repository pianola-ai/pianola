# ADR-PIA-020 - An environment problem leaves the issue ready and opens a new issue in ready
- **Status:** Accepted
- **Date:** 2026-11-25
- **Relations:** supersedes [ADR-PIA-014](ADR-PIA-014%20-%20A%20problem%20that%20prevents%20the%20work%20from%20starting%20goes%20to%20whoever%20can%20fix%20it.md)
- **See:** [README](../../../README.md)

## Context
[ADR-PIA-014](ADR-PIA-014%20-%20A%20problem%20that%20prevents%20the%20work%20from%20starting%20goes%20to%20whoever%20can%20fix%20it.md) sends a problem that prevents the work from starting to whoever can fix it, and for an unhealthy environment has the coordinator move the first issue back to `ready`. With [ADR-PIA-018](ADR-PIA-018%20-%20The%20role%20that%20finishes%20a%20step%20of%20the%20work%20moves%20the%20issue.md) the developer moves an issue to `in_progress` only after it has checked that its workspace is healthy, so an issue whose environment is unhealthy has never left `ready`. The same decision has every issue enter the workflow in `ready`.

## Decision
A developer who finds, before starting the work, a problem that prevents it does not start. It removes what it created, leaves the issue in `ready`, and ends its report with a marker on the first line ([ADR-PIA-009](ADR-PIA-009%20-%20Roles%20communicate%20through%20typed%20comments%20and%20short%20reports.md)), chosen by who can fix the problem:

- **A change to the repository fixes it:** today, an environment that is not healthy. The report starts with `ENVIRONMENT PROBLEM:`, followed by the evidence. The coordinator creates an issue for the failure in `ready`, or uses the one it already created for the same failure, launches a developer on it, and declares in the tracker that the first issue is blocked by the new one. When the fix is merged, the first issue can start again. The developer of the fix is told that the environment is known to be unhealthy, and goes on despite it.
- **Only the human can fix it:** every other case. The report starts with `DECISION NEEDED:`, followed by the question, and the coordinator brings it to the human.

The reviewer also checks its workspace. Since the developer's check passed when the work started, a failure there most likely comes from the pull request, and the reviewer reports it as a blocking problem of the review.

## Consequences
- An issue is never developed on an unhealthy environment, and the fix of an environment has an issue, a pull request and a review of its own.
- A failure found by several developers produces one issue, not one for each of them.
- A new kind of problem that a change to the repository can fix should get the same treatment as the environment: a marker of its own and an issue that blocks the first one.
- Code to change, by whoever implements the decision: `plugin/skills/coordinate/SKILL.md` (no longer moves the first issue back to `ready`, creates the fix issue in `ready` instead of moving it to `in_progress`), `plugin/agents/developer.md` (leaves the issue in `ready` when it does not start).
