# ADR-PIA-014 - A problem that prevents the work from starting goes to whoever can fix it
- **Status:** Superseded by [ADR-PIA-020](ADR-PIA-020%20-%20An%20environment%20problem%20leaves%20the%20issue%20ready%20and%20opens%20a%20new%20issue%20in%20ready.md)
- **Date:** 2026-11-24
- **Relations:** none
- **See:** [README](../../../README.md)

## Context
Before writing any code, a developer can find that the work cannot start: the environment of its workspace is not healthy ([ADR-PIA-013](ADR-PIA-013%20-%20The%20project%20defines%20when%20an%20environment%20is%20healthy.md)), the workspace cannot be created, the project file lacks something it needs, or the issue cannot be done as written. Going on would mean either working on something that will fail for reasons that are not the issue's, or deciding something that is not the developer's to decide. Some of these problems can be fixed by a change to the repository, which a developer can make; others only by the human ([ADR-PIA-001](ADR-PIA-001%20-%20The%20roles%20of%20the%20factory.md)), such as a missing key, a missing credential or a business rule to decide.

## Decision
A developer who finds such a problem does not start the work. It removes what it created, and ends its report with a marker on the first line ([ADR-PIA-009](ADR-PIA-009%20-%20Roles%20communicate%20through%20typed%20comments%20and%20short%20reports.md)), chosen by who can fix the problem:

- **A change to the repository fixes it:** today, an environment that is not healthy. The report starts with `ENVIRONMENT PROBLEM:`, followed by the evidence. The coordinator moves the issue back to `ready`, creates an issue for the failure, or uses the one it already created for the same failure, launches a developer on it, and declares in the tracker that the first issue is blocked by the new one. When the fix is merged, the first issue is ready again. The developer of the fix is told that the environment is known to be unhealthy, and goes on despite it.
- **Only the human can fix it:** every other case. The report starts with `DECISION NEEDED:`, followed by the question, and the coordinator brings it to the human.

The reviewer also checks its workspace. Since the developer's check passed when the work started, a failure there most likely comes from the pull request, and the reviewer reports it as a blocking problem of the review.

## Consequences
- An issue is never developed on an unhealthy environment, and the fix of an environment has an issue, a pull request and a review of its own.
- A failure found by several developers produces one issue, not one for each of them.
- A new kind of problem that a change to the repository can fix should get the same treatment as the environment: a marker of its own and an issue that blocks the first one.
- Nothing to change outside the register: the decision describes the current state.
