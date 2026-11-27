# ADR-PIA-013 - The project defines when an environment is healthy
- **Status:** Superseded by [ADR-PIA-017](ADR-PIA-017%20-%20A%20command%20defines%20when%20an%20environment%20is%20healthy.md)
- **Date:** 2026-11-24
- **Relations:** none
- **See:** [README](../../../README.md)

## Context
A workspace can be checked to say whether its environment is healthy ([ADR-PIA-011](ADR-PIA-011%20-%20A%20workspace%20is%20an%20isolated%20place%20where%20one%20role%20works%20on%20one%20issue.md)). What an environment contains changes from project to project, as does what it means for it to work: some projects have no environment beyond the code, others a set of services that must all be running ([ADR-PIA-004](ADR-PIA-004%20-%20One%20project%20file%20holds%20everything%20that%20changes%20between%20projects.md)). The roles cannot know by themselves when an environment is working.

## Decision
An environment is healthy when the project's check of its workspace passes. The project file gives one check, `workspace.check`, that holds for every workspace: the developer's, the reviewer's and the human's ([ADR-PIA-012](ADR-PIA-012%20-%20How%20each%20role%20uses%20its%20workspace.md)). The check names the workspace it runs on through the folder of that workspace, so the same check serves every role. A check is either a command, whose failure means the environment is not healthy, or a criterion in words that the role applies to the output of the command the criterion names. The environment is also not healthy when the command that creates the workspace fails because of its services. A workspace whose project file gives no check is taken as healthy.

## Consequences
- The plugin never judges an environment by its own criteria: if the check is wrong or missing, the roles do not notice a broken environment.
- A project with an environment should give a check.
- Nothing to change outside the register: the decision describes the current state.
