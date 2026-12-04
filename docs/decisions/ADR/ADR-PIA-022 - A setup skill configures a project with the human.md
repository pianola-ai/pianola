# ADR-PIA-022 - A setup skill configures a project with the human
- **Status:** Superseded by [ADR-PIA-038](ADR-PIA-038%20-%20The%20setup%20skill%20creates%20on%20the%20tracker%20and%20the%20git%20host%20what%20the%20human%20approves.md)
- **Date:** 2026-11-26
- **Relations:** none
- **See:** [README](../../../README.md)

## Context
A project works with the factory once it has its two project files, `.pianola/config.yaml` and `.pianola/rules.md` ([ADR-PIA-016](ADR-PIA-016%20-%20The%20project%20configuration%20is%20a%20config%20file%20and%20a%20rules%20file.md)), and once the tools of its tracker and git host are installed and signed in. Nothing in the plugin helps to write those files: a project starts from the examples and the schema, and has to know which keys it needs, which take the default of a profile ([ADR-PIA-005](ADR-PIA-005%20-%20Profiles%20give%20the%20defaults%20of%20each%20tracker%20and%20pull%20request%20host.md)), and which commands its environment needs. The setup touches the human's machine, accounts and tracker, where agents act only within what the human approves ([ADR-PIA-015](ADR-PIA-015%20-%20Agents%20act%20only%20within%20what%20the%20human%20has%20approved.md)).

## Decision
A skill of the plugin, `setup`, configures a project with the human, in the human's session.

- **Its phases:** it surveys the folder, works out the tracker and the git host from what the project holds, lets the human confirm or choose them among the supported ones, checks the tools they need, and goes through the configuration with the human, group by group, up to the two project files.
- **It reads until the human approves:** it writes the project files only after the human has approved them, and changes the folder, such as with `git init`, only when it can no longer put it off and with the human's permission. It does not commit the files.
- **It does not act on the tracker or the git host:** it checks what exists, and tells the human what to create, such as missing workflow states or the remote repository.
- **Profiles describe what the setup needs:** the supported systems are the profiles of the plugin, and each profile declares the tools its system needs and the commands the setup uses, so that a new profile brings them along.
- **On a project already set up:** it reviews the existing files with the human, proposing the values already written, and changes only what the human corrects. Checking whether existing files are still valid is not its work.

## Consequences
- A new project needs no knowledge of the schema to start: the human answers questions and approves the files.
- Every profile has a section of requirements and a section of setup commands; a profile without them cannot be chosen in the setup. Created in PIA-9: `plugin/skills/setup/SKILL.md`, the sections in `plugin/trackers/jira.md` and `plugin/git_hosts/github.md`.
- The setup cannot create what lives outside the repository: the human still creates workflow states and the remote repository by hand.
- The validity of existing project files is left to a check of the factory's health, to be designed apart.
- The README documents the setup; the diagrams that show the skills of the plugin are updated with `diagram-keeper`.
