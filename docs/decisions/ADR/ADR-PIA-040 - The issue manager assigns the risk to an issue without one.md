# ADR-PIA-040 - The issue manager assigns the risk to an issue without one
- **Status:** Accepted
- **Date:** 2026-12-07
- **Relations:** none

## Context
Every issue has a risk level, assigned when it is written ([ADR-PIA-010](ADR-PIA-010%20-%20High%20and%20low%20risk%20levels%20decide%20what%20passes%20through%20the%20human.md)). An issue written without one cannot be worked until the human assigns it. The issue manager already completes what an issue leaves open with a cited source ([ADR-PIA-034](ADR-PIA-034%20-%20The%20issue%20manager%20fills%20the%20gaps%20of%20an%20issue%20only%20with%20a%20cited%20source.md)), and the criteria of the section "Risk" of the rules are such a source. A level of low given by default would count an issue nobody judged as one judged low, and the reviewer, who only looks for reasons to raise the level ([ADR-PIA-039](ADR-PIA-039%20-%20The%20reviewer%20checks%20the%20sensitive%20paths%20and%20raises%20the%20risk.md)), does not make up for it.

## Decision
An issue without a risk level can be worked. Before the developer starts, the issue manager judges it against the criteria of the section "Risk" of the rules: low only when the criteria clearly say so, high when they say high or do not settle it. It does not ask the human. It adds the label and writes a `Risk assigned:` comment with the level and the criterion.

When the tracker has no command to add the label, the comment gives the level until the human adds the label.

## Consequences
- The coordinator no longer skips the issues without a risk level.
- A doubt about the level ends in high: the error goes towards the human's test, not away from it. Only the human brings the level back to low.
- The reviewer's checks stay as they are, on the level the issue manager assigned.
- A new key of the config file, `tracker.issue_label.add`, with a default in the profiles `trackers/jira.md` and `trackers/github.md`. Projects that set their tracker commands by hand need it, or fall back on the comment.
- The changes: `plugin/agents/issue-manager.md`, `plugin/skills/coordinate/SKILL.md`, `plugin/protocol/risk.md`, `plugin/protocol/comments.md`, `plugin/protocol/project-file.md`, `plugin/protocol/config.schema.json`, `plugin/examples/config.yaml`, the two tracker profiles. The diagrams `communication-matrix` and `human-control-points` are aligned with `diagram-keeper`.
