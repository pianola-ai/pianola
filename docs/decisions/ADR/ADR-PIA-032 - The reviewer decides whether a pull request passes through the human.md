# ADR-PIA-032 - The reviewer decides whether a pull request passes through the human
- **Status:** Accepted
- **Date:** 2026-12-02
- **Relations:** supersedes [ADR-PIA-019](ADR-PIA-019%20-%20The%20reviewer%20decides%20whether%20a%20pull%20request%20passes%20through%20the%20human.md)
- **See:** [README](../../../README.md)

## Context
[ADR-PIA-019](ADR-PIA-019%20-%20The%20reviewer%20decides%20whether%20a%20pull%20request%20passes%20through%20the%20human.md) says which pull requests pass through the human. It does not say whether the human's test still holds when, after it, the branch is brought up to date with resolved conflicts and reviewed again ([ADR-PIA-030](ADR-PIA-030%20-%20The%20role%20that%20finishes%20a%20step%20of%20the%20work%20moves%20the%20issue.md)): repeating every test would cost the human one for each conflict, and repeating none would merge code different from the tested one.

## Decision
Every issue has a risk level, `high` or `low`, assigned when the issue is written and recorded as its label in the tracker.

After a positive review the reviewer decides whether the pull request needs the human:

- **high:** always. The reviewer moves the issue to `human_review`.
- **low:** when the boolean key `risk.low.needs_human_review` of the config file is `true`, its default, the reviewer moves the issue to `human_review`; when it is `false`, to `ready_to_merge`. The issue manager gives the reviewer the value of the key together with the risk level.

After every round of fixes the reviewer checks the pull request again, at any risk level.

After resolved conflicts, the issue manager judges whether they touch what the human tested. The test is still valid only if there has been one and the issue manager is certain that they do not: then a positive re-check brings the issue back to `ready_to_merge` at any risk level. In every other case the rule above applies. A risk raised in that re-check makes the test no longer valid.

The criteria that decide the level, and the paths that count as sensitive, are in the section "Risk" of the rules of the project. The risk of a pull request can only be raised, from low to high: when it touches a sensitive path, or when the reviewer suspects a problem that the criteria call high risk. Only the human brings a level back to low. The level that counts is the one after any raise. The risk levels are part of the protocol ([ADR-PIA-006](ADR-PIA-006%20-%20The%20protocol%20holds%20the%20rules%20shared%20by%20all%20roles.md)).

## Consequences
- An issue without a risk level is not started: the coordinator asks the human for it.
- A wrong level errs on the side of the human: an agent can only add work for the human, never take it away. The one exception is the judgment on the conflicts, where certainty is required.
- A low-risk pull request costs one more review for every round of fixes.
- The changes are part of PIA-17: `plugin/protocol/risk.md`, `plugin/agents/issue-manager.md`, `plugin/agents/reviewer.md`, `plugin/skills/coordinate/SKILL.md`.
