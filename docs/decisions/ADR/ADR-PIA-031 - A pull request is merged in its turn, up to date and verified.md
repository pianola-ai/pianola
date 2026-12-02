# ADR-PIA-031 - A pull request is merged in its turn, up to date and verified
- **Status:** Accepted
- **Date:** 2026-12-02
- **Relations:** none
- **See:** [README](../../../README.md)

## Context
A pull request in `ready_to_merge` ([ADR-PIA-030](ADR-PIA-030%20-%20The%20role%20that%20finishes%20a%20step%20of%20the%20work%20moves%20the%20issue.md)) has been reviewed and checked against the base branch of that moment. If another one is merged first, the two can be correct each by itself and wrong together, even without conflicts. Several issues go forward at the same time ([ADR-PIA-027](ADR-PIA-027%20-%20An%20issue%20manager%20follows%20each%20issue.md)), each with its own issue manager, which does not know the others.

The base branch can also be moved by people, or by another coordinator.

## Decision
The coordinator gives the merge turn to one issue manager at a time. The merge turn is the permission to bring a branch up to date, verify it and merge it, and it comes back to the coordinator when that issue manager ends. It is not an approval: the approval is the state `ready_to_merge`.

With the turn, the issue manager merges only a branch that contains the latest remote base branch and whose automated checks have passed on that commit:

- **The branch is behind:** the developer brings it up to date ([ADR-PIA-025](ADR-PIA-025%20-%20A%20branch%20is%20brought%20up%20to%20date%20by%20merging%20the%20base%20branch.md)). Without conflicts the automated checks are enough; with resolved conflicts the pull request is reviewed again.
- **The base branch moves in the meantime:** the issue manager starts again from bringing the branch up to date.
- **What cannot go on does not keep the turn:** if the checks fail or take too long, the review finds problems, the human is needed or the host refuses the merge, the issue manager returns the turn with one of the reasons fixed by the protocol, and the coordinator goes on with another pull request.

The coordinator chooses the order that makes the other merges easier, unless the human gives one. A pull request whose checks are too slow goes after the others, and the second time in a row the coordinator tells the human.

The last check and the merge are two separate steps, so the base branch can still move in between. The issue manager recognizes it after the merge and then reads the checks of the merged commit. Only the git host can prevent it, and `setup` recommends the human the protection that does.

## Consequences
- The merges of a project are in sequence, and the time of the automated checks bounds how many there are.
- A pull request may wait for the checks more than once.
- If issue managers of different coordinators merge at the same time, the turn does not order them: the checks before the merge, and the protection of the base branch, do.
- The steps that need no judgment are performed by a script of the plugin, because a mistake in them ends in a wrong merge, which is hard to undo, and an agent would perform them by interpreting output written for people.
- The changes are part of PIA-17: `plugin/scripts/merge-turn.py`, `checks/merge-turn.py`, `plugin/agents/issue-manager.md`, `plugin/agents/developer.md`, `plugin/skills/coordinate/SKILL.md`, `plugin/skills/setup/SKILL.md`, `plugin/protocol/reports.md`, `plugin/protocol/config.schema.json` (`coordination.max_checks_wait_minutes`, `git_host.commit.checks`, `git_host.pr.checks_count`), `plugin/examples/config.yaml` and `plugin/git_hosts/github.md`.
