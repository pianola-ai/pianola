# ADR-PIA-011 - A workspace is an isolated place where one role works on one issue
- **Status:** Superseded by [ADR-PIA-021](ADR-PIA-021%20-%20A%20workspace%20is%20created%2C%20checked%2C%20started%2C%20stopped%20and%20removed.md)
- **Date:** 2026-11-24
- **Relations:** none
- **See:** [README](../../../README.md)

## Context
Several developers and reviewers work at the same time on the same repository ([ADR-PIA-003](ADR-PIA-003%20-%20Developer%20and%20reviewer%20are%20subagents%20defined%20by%20the%20plugin.md)). If they shared a folder, a branch or a running environment, each would see and break the work of the others. What a role needs to work on an issue also changes from project to project: some projects need only the code, others a running environment with its own services.

## Decision
A workspace is the place where one role works on one issue, isolated from every other workspace and from the main folder of the repository, where no role works.

- **What it contains:** a git worktree, and whatever else the project needs to work on the issue, such as a running environment.
- **Its life:** a workspace is created, checked, stopped and removed. Checking it says whether its environment is healthy, so that the work can start; stopping it frees what consumes resources without deleting anything. The project file gives the command for each step; where it gives none, the role uses git alone, and a workspace without an environment has nothing to check or stop.
- **Its owner:** the role that creates a workspace owns it, and only the owner removes it. Removing a workspace includes checking that nothing of it remains, with the leftovers the project file says to look for.

## Consequences
- Two workspaces never share files or services, so the roles working in them cannot interfere with each other, except through what they push to the repository.
- Every workspace has one owner who answers for its removal.
- Nothing to change outside the register: the decision describes the current state.
