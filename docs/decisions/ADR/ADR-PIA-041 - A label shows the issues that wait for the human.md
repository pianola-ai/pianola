# ADR-PIA-041 - A label shows the issues that wait for the human
- **Status:** Accepted
- **Date:** 2026-12-07
- **Relations:** none

## Context
The roles read the state of the work from the tracker ([ADR-PIA-008](ADR-PIA-008%20-%20The%20tracker%20and%20the%20pull%20requests%20hold%20the%20state%20of%20the%20work.md)). When the issue manager needs a choice of the human, it writes a `Question:` comment ([ADR-PIA-034](ADR-PIA-034%20-%20The%20issue%20manager%20fills%20the%20gaps%20of%20an%20issue%20only%20with%20a%20cited%20source.md)), and the human's decision reaches the issue in a `Human answer:` comment ([ADR-PIA-029](ADR-PIA-029%20-%20The%20words%20of%20the%20human%20reach%20the%20agents%20as%20comments%20of%20the%20issue.md), [ADR-PIA-037](ADR-PIA-037%20-%20The%20issue%20manager%20may%20talk%20with%20the%20human%20about%20its%20issue.md)). To know which issues wait for the human, a role must read the comments of every issue. A state would not do: an issue with an open question can be in `ready`, `in_progress` or `in_review`, and the state says where the work stands ([ADR-PIA-018](ADR-PIA-018%20-%20The%20role%20that%20finishes%20a%20step%20of%20the%20work%20moves%20the%20issue.md)).

## Decision
A label of the tracker, `workflow.label.human_needed`, marks an issue that waits for an intervention of the human. It adds a fact to the state of the issue and does not replace it. Today one case puts it: the issue manager, when it writes a `Question:`. Whoever writes the `Human answer:` takes it away: the coordinator, or the issue manager, also when it copies an answer the human gave in the tracker. Until then the label stays, and the coordinator, finding an answer after the `Question:`, launches the issue manager.

The command `tracker.issue.list.human_needed` lists the issues with the label. Without it, the coordinator finds them by reading the comments.

## Consequences
- The label is named in `workflow.label`, a key with a default value, `human:needed`: projects already set up keep working without changes. On a tracker where a label must exist before it is used, the setup creates it.
- New keys of the config file: `workflow.label.human_needed`, `tracker.issue_label.remove` and `tracker.issue.list.human_needed`. The placeholder `{label}` covers the labels of `workflow.label` too.
- Without `tracker.issue_label.add` or `tracker.issue_label.remove`, the comment is written anyway and the report asks the human to put or take away the label.
- The search of both trackers sees a label put or taken away only after a few seconds.
- The changes: `plugin/protocol/states.md`, `plugin/protocol/comments.md`, `plugin/protocol/project-file.md`, `plugin/protocol/config.schema.json`, `plugin/protocol/config.default.yaml`, `plugin/examples/config.yaml`, `plugin/agents/issue-manager.md`, `plugin/skills/coordinate/SKILL.md`, `plugin/skills/setup/SKILL.md`, the two tracker profiles. The diagrams are aligned with `diagram-keeper`.
