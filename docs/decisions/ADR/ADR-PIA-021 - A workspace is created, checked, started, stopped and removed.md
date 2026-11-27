# ADR-PIA-021 - A workspace is created, checked, started, stopped and removed
- **Status:** Accepted
- **Date:** 2026-11-26
- **Relations:** supersedes [ADR-PIA-011](ADR-PIA-011%20-%20A%20workspace%20is%20an%20isolated%20place%20where%20one%20role%20works%20on%20one%20issue.md)
- **See:** [README](../../../README.md)

## Context
[ADR-PIA-011](ADR-PIA-011%20-%20A%20workspace%20is%20an%20isolated%20place%20where%20one%20role%20works%20on%20one%20issue.md) defines a workspace as the place where one role works on one issue, and gives it four steps: created, checked, stopped and removed. Stopping frees what consumes resources without deleting anything, and [ADR-PIA-012](ADR-PIA-012%20-%20How%20each%20role%20uses%20its%20workspace.md) relies on it: the developer stops its workspace when it ends its work and keeps it, because it may have to address a review. A stopped workspace has no step that brings its environment back, so the work in it can resume only by creating it again.

## Decision
A workspace is the place where one role works on one issue, isolated from every other workspace and from the main folder of the repository, where no role works.

- **What it contains:** a git worktree, and whatever else the project needs to work on the issue, such as a running environment.
- **Its life:** a workspace is created, checked, started, stopped and removed. Checking it says whether its environment is healthy, so that the work can start; starting it brings up its environment, also after a stop; stopping it frees what consumes resources without deleting anything. The project file gives the command for each step; where it gives none, the role uses git alone, and a workspace without an environment has nothing to check, start or stop.
- **The same life for every role:** the steps, and the keys of the project file that give their commands, are the same for every workspace, whichever role works in it. When and by whom each step is used is the role's concern ([ADR-PIA-012](ADR-PIA-012%20-%20How%20each%20role%20uses%20its%20workspace.md)), not the project file's.
- **Its owner:** the role that creates a workspace owns it, and only the owner removes it. Removing a workspace includes checking that nothing of it remains, with the leftovers the project file says to look for.

## Consequences
- Two workspaces never share files or services, so the roles working in them cannot interfere with each other, except through what they push to the repository.
- Every workspace has one owner who answers for its removal.
- A stopped workspace can be brought back with its start command, without creating it again.
- The config file gives every workspace the same keys: `create`, `start`, `stop`, `remove`, `leftovers` and `worktree_dir`. To change, in PIA-7: `plugin/protocol/config.schema.json`, `plugin/protocol/project-file.md`, `plugin/agents/developer.md`, `plugin/agents/reviewer.md`, `plugin/skills/coordinate/SKILL.md`, `plugin/examples/config.yaml`.
- Projects that already use the plugin must rename their workspace keys in their config file, which the schema validation then rejects until they do; Sail Plus is changed in PIA-7.
