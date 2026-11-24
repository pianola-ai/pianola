# ADR-SF-004 - One project file holds everything that changes between projects
- **Status:** Superseded by [ADR-SF-016](ADR-SF-016%20-%20The%20project%20configuration%20is%20a%20config%20file%20and%20a%20rules%20file.md)
- **Date:** 2026-11-24
- **Relations:** none
- **See:** [README](../../../README.md)

## Context
The roles of [ADR-SF-001](ADR-SF-001%20-%20The%20roles%20of%20the%20factory.md) do the same work on any project, but each project has its own tracker, its own commands to create a workspace, run the tests or merge, and its own rules on how code is written and reviewed. If those differences were written in the definitions of the roles, the definitions would have to change for each project.

## Decision
The definitions of the roles do not depend on any project. Everything that changes from project to project is in one file at the root of the project, `.software-factory/project.md`:

- **YAML header:** values and commands, read by key in the form `section.key`.
- **Body:** the project's rules in words, in a section "All agents" and one section for each role. Each role reads "All agents" and its own section.

Every role starts by reading the project file, and stops if the file is missing. The project file can also set the model of each agent type, in place of the default of its definition.

## Consequences
- Adopting the factory in a project means writing its project file, without touching the plugin.
- A behaviour the plugin needs from a project becomes a key or a section of the project file, and the role definitions refer to it by name.
- Nothing to change outside the register: the decision describes the current state.
