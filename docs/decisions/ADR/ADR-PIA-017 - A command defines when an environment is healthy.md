# ADR-PIA-017 - A command defines when an environment is healthy
- **Status:** Accepted
- **Date:** 2026-11-24
- **Relations:** supersedes [ADR-PIA-013](ADR-PIA-013%20-%20The%20project%20defines%20when%20an%20environment%20is%20healthy.md)
- **See:** [README](../../../README.md)

## Context
[ADR-PIA-013](ADR-PIA-013%20-%20The%20project%20defines%20when%20an%20environment%20is%20healthy.md) let a project's check be either a command or a criterion in words that the role applies to the output of a command. Whether an environment is healthy decides whether the work starts, whether an issue for the environment is created and whether a review is blocked; a criterion applied by reading an output can give different answers from one agent to the next. The config file holds only values and commands ([ADR-PIA-016](ADR-PIA-016%20-%20The%20project%20configuration%20is%20a%20config%20file%20and%20a%20rules%20file.md)).

## Decision
An environment is healthy when the project's check of its workspace exits with 0. The check is a command, `workspace.check` in the config file, that holds for every workspace: the developer's, the reviewer's and the human's ([ADR-PIA-012](ADR-PIA-012%20-%20How%20each%20role%20uses%20its%20workspace.md)). It names the workspace it runs on through the folder of that workspace. The environment is also not healthy when the command that creates the workspace fails because of its services. A workspace whose project gives no check is taken as healthy.

## Consequences
- The plugin never judges an environment by its own criteria: if the check is wrong or missing, the roles do not notice a broken environment.
- A project with an environment should give a check command; a project that described its check in words has to turn it into a command.
- Nothing to change outside the register: the decision describes the current state.
