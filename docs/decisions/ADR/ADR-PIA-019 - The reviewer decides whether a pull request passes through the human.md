# ADR-PIA-019 - The reviewer decides whether a pull request passes through the human
- **Status:** Superseded by [ADR-PIA-032](ADR-PIA-032%20-%20The%20reviewer%20decides%20whether%20a%20pull%20request%20passes%20through%20the%20human.md)
- **Date:** 2026-11-25
- **Relations:** supersedes [ADR-PIA-010](ADR-PIA-010%20-%20High%20and%20low%20risk%20levels%20decide%20what%20passes%20through%20the%20human.md)
- **See:** [README](../../../README.md)

## Context
[ADR-PIA-010](ADR-PIA-010%20-%20High%20and%20low%20risk%20levels%20decide%20what%20passes%20through%20the%20human.md) sends a low-risk pull request to `ready_to_merge` and, when the project file sets `merge.low_risk` to `ask`, has the coordinator bring it to the human from there. With [ADR-PIA-018](ADR-PIA-018%20-%20The%20role%20that%20finishes%20a%20step%20of%20the%20work%20moves%20the%20issue.md) `ready_to_merge` always means that the pull request is approved, so a pull request waiting for the human cannot be in it. The key `merge.low_risk` no longer decides whether the coordinator merges by itself, but whether a low-risk pull request needs the human, and its value `ask` does not say that. [ADR-PIA-010](ADR-PIA-010%20-%20High%20and%20low%20risk%20levels%20decide%20what%20passes%20through%20the%20human.md) also lets the coordinator accept a developer's fixes on a low-risk pull request without a second check, which [ADR-PIA-018](ADR-PIA-018%20-%20The%20role%20that%20finishes%20a%20step%20of%20the%20work%20moves%20the%20issue.md) does not allow: only the reviewer moves an issue out of `in_review`.

## Decision
Every issue has a risk level, `high` or `low`, assigned when the issue is written and recorded as its label in the tracker.

After a positive review the reviewer decides whether the pull request needs the human:

- **high:** always. The reviewer moves the issue to `human_review`.
- **low:** when the boolean key `risk.low_needs_human_review` of the project file is `true`, its default, the reviewer moves the issue to `human_review`; when it is `false`, to `ready_to_merge`. The coordinator gives the reviewer the value of the key together with the risk level.

In `human_review` the coordinator prepares the environment where the human tests the change, at any risk level. In `ready_to_merge` the coordinator merges the pull request once the automated checks pass, at any risk level. After every round of fixes the reviewer checks the pull request again, at any risk level.

The criteria that decide the level, and the paths that count as sensitive, are in the section "Risk" of the rules of the project. The risk of a pull request can only be raised, from low to high: when it touches a sensitive path, or when the reviewer suspects a problem that the criteria call high risk. Only the human brings a level back to low. The level that counts is the one after any raise. The risk levels are part of the protocol ([ADR-PIA-006](ADR-PIA-006%20-%20The%20protocol%20holds%20the%20rules%20shared%20by%20all%20roles.md)).

## Consequences
- An issue without a risk level is not started: the coordinator asks the human for it.
- A wrong level errs on the side of the human: an agent can only add work for the human, never take it away.
- A low-risk pull request costs one more review for every round of fixes.
- The key `merge.low_risk` and the block `merge` are removed from the project file. Projects already using the plugin must replace `merge.low_risk: automatic` with `risk.low_needs_human_review: false`, and remove `merge.low_risk: ask`: with the block left in place the validation of the config file rejects it.
- Code to change, by whoever implements the decision: `plugin/protocol/config.schema.json` (new key, block `merge` removed), `plugin/protocol/risk.md`, `plugin/protocol/project-file.md` if it describes the key, `plugin/agents/reviewer.md` (chooses with the new key, re-checks at any risk), `plugin/skills/coordinate/SKILL.md` (passes the key to the reviewer, launches the re-check at any risk, prepares the test environment and merges at any risk).
