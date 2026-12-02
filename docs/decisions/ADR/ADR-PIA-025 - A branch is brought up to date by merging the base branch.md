# ADR-PIA-025 - A branch is brought up to date by merging the base branch
- **Status:** Accepted
- **Date:** 2026-12-02
- **Relations:** none
- **See:** none

## Context
While an issue is being worked on, the base branch moves on, and the branch of the issue has to be brought up to date with it. This can be done with a merge of the base branch or with a rebase on it. No decision says which, and the choice affects how the agents work:

- **The work is done by an agent.** The developer resolves the conflicts itself, in its own context ([ADR-PIA-003](ADR-PIA-003%20-%20Developer%20and%20reviewer%20are%20subagents%20defined%20by%20the%20plugin.md)). Every state of the code it has to understand takes up context and is one more chance of a mistake.
- **The change is reviewed in rounds.** After every round of fixes the reviewer checks the pull request again ([ADR-PIA-019](ADR-PIA-019%20-%20The%20reviewer%20decides%20whether%20a%20pull%20request%20passes%20through%20the%20human.md)), looking at the changes made since its review. It must be able to tell them from what it has already reviewed.
- **The state of the work must be readable from its sources.** Every role reads the state from the tracker and the pull requests instead of relying on memory ([ADR-PIA-008](ADR-PIA-008%20-%20The%20tracker%20and%20the%20pull%20requests%20hold%20the%20state%20of%20the%20work.md)), so an agent must be able to resume the work of another.
- **A force push needs the human.** No agent can approve one ([ADR-PIA-015](ADR-PIA-015%20-%20Agents%20act%20only%20within%20what%20the%20human%20has%20approved.md)), so a procedure that requires it stops and waits for the human.

Against these needs, the two options compare as follows.

*Rebase:*
- **For:** the branch is a continuous sequence of the issue's own commits on top of the base branch. It reads without filters, and reordering or joining its commits before the pull request is simple. It is the habit of many developers.
- **Against:** the commits are applied one by one, so the same conflict can come back on several intermediate states, and the cost grows with the number of commits. The reviewed commits are replaced by new ones, so the hashes cited in the comments are no longer in the branch, and seeing what changed requires comparing two versions of it. Once the branch is pushed, every update requires a force push.

*Merge:*
- **For:** the conflicts are resolved once, on the final state. The reviewed commits stay as they are, and the resolution is in one commit that can be inspected by itself. A normal push is enough, and the previous state of the branch stays reachable from it.
- **Against:** each update adds a merge commit, a plain log mixes the commits of the base branch with the issue's own, and reordering the commits after an update is harder.

## Decision
The developer brings the branch of its issue up to date by merging the base branch into it, and publishes it with a normal push. It does not rebase the branch.

The reasons, in order of weight:

1. **Fewer states to reason about:** with conflicts and many commits, a rebase multiplies the states the developer has to understand. This is the case where its context matters most.
2. **The review stays valid:** what has been reviewed does not change, and what the update adds can be told apart.
3. **No stop and no exception:** a rebase would make the human approve every update of a pushed branch, or require an exception to [ADR-PIA-015](ADR-PIA-015%20-%20Agents%20act%20only%20within%20what%20the%20human%20has%20approved.md) for a benefit that the factory does not use today.

The advantages of the rebase serve whoever reads the branch or prepares its commits by hand. The developer has no step that reorders its commits, and the commits of the base branch can be left out of the log with `git log <base>..<branch>` or `--first-parent`. Without conflicts the cost of the two operations is almost the same, so this case does not change the choice.

## Consequences
- The branch contains a merge commit for each update.
- Whoever wants to reorder the commits after an update finds it harder. Rewriting them from scratch is still possible, with a reset to the merge base.
- The decision is worth reconsidering if the developer gets a step that reorders its commits after the branch is pushed. A step that reorders them before the first push does not affect it: it needs no force push, and the later updates are still merges.
- `plugin/agents/developer.md` already forbids the rebase and asks for a normal merge: nothing to change outside the register.
