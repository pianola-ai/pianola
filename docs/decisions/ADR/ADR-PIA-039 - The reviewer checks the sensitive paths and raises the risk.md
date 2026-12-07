# ADR-PIA-039 - The reviewer checks the sensitive paths and raises the risk
- **Status:** Accepted
- **Date:** 2026-12-07
- **Relations:** none

## Context
The reviewer chooses the state of the issue after a positive review, on the risk level after any raise ([ADR-PIA-032](ADR-PIA-032%20-%20The%20reviewer%20decides%20whether%20a%20pull%20request%20passes%20through%20the%20human.md)). If another role changes the label, the state and the label of the issue disagree until that role acts. A check of the sensitive paths left inside the review of the content, which is long and made of judgments, can be skipped without anyone noticing, and a low-risk pull request on a sensitive path can then be merged without the human.

## Decision
Only the reviewer checks the sensitive paths and raises the risk. At every review and re-check, before the review of the content, it lists the files of the pull request and compares them with the sensitive paths of the section "Risk" of the rules, and writes in its report that the check was done. When it raises the risk it changes the label from low to high and writes the `Risk raised:` comment in the issue, before moving the issue.

When the tracker has no command to change the label, the reviewer writes the comment anyway, the comment makes the level high, and the issue manager asks the human to change the label.

## Consequences
- At the end of a review the risk level and the state of the issue are aligned, by the same role.
- The sensitive paths are checked once per review, not twice: the explicit step of the reviewer is the guarantee.
- The `Risk raised:` comment is written by the reviewer. In issues started with an earlier version of the plugin it may carry `[Issue manager]` and counts the same. No key of the config file changes.
- The changes: `plugin/agents/reviewer.md`, `plugin/agents/issue-manager.md`, `plugin/protocol/risk.md`, `plugin/protocol/comments.md`. The diagram `docs/diagrams/communication-matrix` shows `Risk raised` and is aligned with `diagram-keeper`.
