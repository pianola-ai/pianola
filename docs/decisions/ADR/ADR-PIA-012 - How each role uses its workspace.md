# ADR-PIA-012 - How each role uses its workspace
- **Status:** Superseded by [ADR-PIA-028](ADR-PIA-028%20-%20How%20each%20role%20uses%20its%20workspace.md)
- **Date:** 2026-11-24
- **Relations:** none
- **See:** [README](../../../README.md)

## Context
Every role works in a workspace of its own, owned and removed by whoever creates it ([ADR-PIA-011](ADR-PIA-011%20-%20A%20workspace%20is%20an%20isolated%20place%20where%20one%20role%20works%20on%20one%20issue.md)). The roles of [ADR-PIA-001](ADR-PIA-001%20-%20The%20roles%20of%20the%20factory.md) need different things from it: the developer changes the code and may have to come back to it after a review, the reviewer reads what was pushed, and the human tests a high-risk pull request by hand before merging it ([ADR-PIA-010](ADR-PIA-010%20-%20High%20and%20low%20risk%20levels%20decide%20what%20passes%20through%20the%20human.md)). The human is not an agent, and does not create or remove workspaces.

## Decision
- **Developer:** creates its workspace on a new branch from the up-to-date base branch. When it ends its work it stops the workspace but keeps it, because it may have to address a review. It removes it when the coordinator tells it that the pull request is merged.
- **Reviewer:** creates its workspace detached from the remote branch of the pull request, so that it reviews what was pushed, and removes it when the review or the re-check ends.
- **Human:** works in a workspace that the coordinator creates when the issue reaches `human_review`, built from the pushed branch. The coordinator owns it, and removes it after the merge or when the issue leaves `human_review` without a merge.
- **Coordinator:** has no workspace to work in, because it does not change code. Besides the human's, after the merge it tells the developer to clean up, and checks that nothing of the issue remains.

## Consequences
- The developer's workspace lives from the start of the issue to the merge; the reviewer's and the human's are rebuilt from the pushed branch each time.
- Nothing remains of an issue after its merge: each owner removes its workspace, and the coordinator checks it.
- Nothing to change outside the register: the decision describes the current state.
