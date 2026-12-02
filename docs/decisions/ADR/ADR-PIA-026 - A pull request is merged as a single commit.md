# ADR-PIA-026 - A pull request is merged as a single commit
- **Status:** Accepted
- **Date:** 2026-12-02
- **Relations:** none
- **See:** none

## Context
An approved pull request can enter the base branch with a merge commit, a squash merge or a rebase merge. No decision says which, and the choice determines what the history of the base branch is made of. These are the needs of the factory:

- **The unit of work is the issue.** The developer takes one issue to a pull request ([ADR-PIA-001](ADR-PIA-001%20-%20The%20roles%20of%20the%20factory.md)), and the pull request is what is reviewed, tested and approved ([ADR-PIA-019](ADR-PIA-019%20-%20The%20reviewer%20decides%20whether%20a%20pull%20request%20passes%20through%20the%20human.md)). Its description explains the change also after the merge ([ADR-PIA-024](ADR-PIA-024%20-%20The%20pull%20request%20description%20explains%20the%20change%20and%20the%20reviewer%20checks%20it.md)).
- **The single commits have no defined meaning.** No rule says how the developer splits its work into commits, or that each of them works by itself. They also include the merges of the base branch ([ADR-PIA-025](ADR-PIA-025%20-%20A%20branch%20is%20brought%20up%20to%20date%20by%20merging%20the%20base%20branch.md)).
- **Several issues move in parallel.** Their branches are open at the same time, and the history of the base branch must remain readable for the human.
- **The merge must not need new work on the code.** The coordinator merges and does not write code ([ADR-PIA-001](ADR-PIA-001%20-%20The%20roles%20of%20the%20factory.md)), so conflicts already resolved by the developer must not come back.

Against these needs, the three options compare as follows.

*Merge commit:*
- **For:** all the commits stay in the base branch, with the hashes cited in the comments, and a bisect can reach the single commit. Git knows that the branch is merged. `git log --first-parent` shows one line per pull request.
- **Against:** the full graph interleaves the branches and contains their merges of the base branch. It is readable only with the right view, and the commits it keeps have no defined meaning.

*Squash merge:*
- **For:** the base branch is a line with one commit per pull request, readable in any tool. That commit is the change that was reviewed, conflict resolutions included, and it is undone with one revert.
- **Against:** the single commits and their hashes are not in the base branch, and can be consulted only in the pull request. A bisect stops at the pull request. Git may not see the branch as merged. A branch started from another branch not merged yet would find its commits duplicated.

*Rebase merge:*
- **For:** the base branch is a line that keeps the single commits.
- **Against:** the commits are recreated without the merges of the base branch, so resolved conflicts can come back when the coordinator merges. Nothing marks where a pull request begins and ends, and the intermediate states have never been verified by themselves.

## Decision
By default a pull request is merged with a squash merge: each one is a single commit of the base branch. The profile of a git host proposes a command that does so, and a project can set another one ([ADR-PIA-005](ADR-PIA-005%20-%20Profiles%20give%20the%20defaults%20of%20each%20tracker%20and%20pull%20request%20host.md)).

The reasons, in order of weight:

1. **The history follows the unit of work:** each commit of the base branch is a pull request, with its description, its review and its approval. It is also the unit that is undone.
2. **What is lost has little value today:** the single commits are not organized for a reader, and the pull request keeps them.
3. **It fits the update by merge:** the merges of the base branch, accepted by [ADR-PIA-025](ADR-PIA-025%20-%20A%20branch%20is%20brought%20up%20to%20date%20by%20merging%20the%20base%20branch.md) to make the developer's work simpler, do not reach the base branch, and the resolved conflicts do not come back.

The merge commit is the second choice: it also keeps the resolved conflicts, and it loses on readability. The rebase merge is discarded because it contrasts with [ADR-PIA-025](ADR-PIA-025%20-%20A%20branch%20is%20brought%20up%20to%20date%20by%20merging%20the%20base%20branch.md). The duplicated commits of a squash merge do not arise in the factory, because the developer always starts from the base branch ([ADR-PIA-012](ADR-PIA-012%20-%20How%20each%20role%20uses%20its%20workspace.md)).

## Consequences
- A fault is traced to the pull request, not to the single commit: large pull requests make this cost higher.
- The detail of the commits depends on the git host keeping the pull request.
- The developer may have to force the deletion of the local branch. It does so only after checking that the pull request is merged.
- A project whose repository does not allow squash merges sets another command. Projects that already use the plugin keep the command of their config file until they change it.
- The decision is worth reconsidering if the commits of the developer get a meaning of their own, for example with a step that reorders them by functionality before the pull request, or if the factory starts branches from other unmerged branches.
- Code to change, by whoever implements the decision: `plugin/git_hosts/github.md` (proposed `git_host.pr.merge`), `plugin/examples/config.yaml` and `plugin/examples/rules.md` (the example uses `--merge` and says that squash merges are not allowed), `plugin/agents/developer.md` (deletion of the local branch), `plugin/skills/setup/SKILL.md` (repository that does not allow squash merges).
