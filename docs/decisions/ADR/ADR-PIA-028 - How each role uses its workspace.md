# ADR-PIA-028 - How each role uses its workspace
- **Status:** Accepted
- **Date:** 2026-12-02
- **Relations:** supersedes [ADR-PIA-012](ADR-PIA-012%20-%20How%20each%20role%20uses%20its%20workspace.md)
- **See:** [README](../../../README.md)

## Context
Every role works in a workspace of its own, owned and removed by whoever creates it ([ADR-PIA-021](ADR-PIA-021%20-%20A%20workspace%20is%20created%2C%20checked%2C%20started%2C%20stopped%20and%20removed.md)). [ADR-PIA-012](ADR-PIA-012%20-%20How%20each%20role%20uses%20its%20workspace.md) says how each role uses its workspace, and has the coordinator own the one where the human tests. With [ADR-PIA-027](ADR-PIA-027%20-%20An%20issue%20manager%20follows%20each%20issue.md) the coordinator no longer follows the steps of an issue.

[ADR-PIA-012](ADR-PIA-012%20-%20How%20each%20role%20uses%20its%20workspace.md) has the developer start from the up-to-date base branch without saying which: bringing the local base branch up to date means working in the main folder, where no role works, and the local base branch may hold commits that nobody has published. It also says nothing of the remote branch after the merge.

## Decision
- **Developer:** creates its workspace on a new branch from the remote base branch, and neither uses nor updates the local one. When it ends its work it stops the workspace but keeps it, because it may have to address a review or bring the branch up to date. It removes the workspace and the local branch when the issue manager tells it that the pull request is merged.
- **Reviewer:** creates its workspace detached from the remote branch of the pull request, so that it reviews what was pushed, and removes it when the review or the re-check ends.
- **Human:** tests in a workspace that the issue manager creates, when the issue is in `human_review`, from the remote branch of the pull request. The issue manager role owns it: any issue manager of the issue removes it when the work resumes after the test, or after the merge.
- **Issue manager and coordinator:** have no workspace to work in, because they do not change code. After the merge the issue manager tells the developer to clean up, and checks that nothing of the issue remains.

The remote branch is not part of the cleanup: whether it is deleted after the merge is a setting of the git host or of the merge command. Leaving it is the choice that can be undone.

## Consequences
- What a pull request contains does not depend on the state of the main folder.
- The human's workspace is removed as soon as the fixes start: the human who was still testing that version has to wait for the next one.
- Remote branches accumulate in the projects that do not set their deletion.
- The rule on the base branch applies where the project gives no command to create the workspace: where it gives one, that command decides.
- The changes are part of PIA-17: `plugin/agents/developer.md`, `plugin/agents/reviewer.md`, `plugin/agents/issue-manager.md`, `plugin/protocol/safety.md`.
