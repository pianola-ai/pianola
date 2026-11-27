# ADR-PIA-010 - High and low risk levels decide what passes through the human
- **Status:** Superseded by [ADR-PIA-019](ADR-PIA-019%20-%20The%20reviewer%20decides%20whether%20a%20pull%20request%20passes%20through%20the%20human.md)
- **Date:** 2026-11-24
- **Relations:** none
- **See:** [README](../../../README.md)

## Context
After a positive review, a pull request either waits for the human or can be merged without the human: these are the states `human_review` and `ready_to_merge` of [ADR-PIA-007](ADR-PIA-007%20-%20Abstract%20issue%20states%20mapped%20to%20the%20tracker.md). Some changes are costly or hard to undo if they are wrong, and need the human's eyes; making the human look at every change would make the human the bottleneck of the work.

## Decision
Every issue has a risk level, `high` or `low`, assigned when the issue is written and recorded as its label in the tracker.

- **high:** a mistake is costly or hard to undo. After a positive review the pull request goes to `human_review`: the human tests it and merges it. After fixes, the reviewer checks it again.
- **low:** everything else. After a positive review the pull request goes to `ready_to_merge`. The coordinator merges it once the automated checks pass, if the project file allows it with `merge.low_risk` set to `automatic`; otherwise it brings it to the human like a high-risk one. After fixes, the developer's answer is enough and there is no second check.

The criteria that decide the level, and the paths that count as sensitive, are in the section "Risk" of the body of the project file. The risk of a pull request can only be raised, from low to high: when it touches a sensitive path, or when the reviewer suspects a problem that the criteria call high risk. Only the human brings a level back to low. The level that counts is the one after any raise. The risk levels are part of the protocol ([ADR-PIA-006](ADR-PIA-006%20-%20The%20protocol%20holds%20the%20rules%20shared%20by%20all%20roles.md)).

## Consequences
- An issue without a risk level is not started: the coordinator asks the human for it.
- A wrong level errs on the side of the human: an agent can only add work for the human, never take it away.
- Nothing to change outside the register: the decision describes the current state.
