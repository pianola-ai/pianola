# ADR-PIA-038 - The setup skill creates on the tracker and the git host what the human approves
- **Status:** Accepted
- **Date:** 2026-12-04
- **Relations:** supersedes [ADR-PIA-022](ADR-PIA-022%20-%20A%20setup%20skill%20configures%20a%20project%20with%20the%20human.md)
- **See:** [README](../../../README.md)

## Context
The `setup` skill does not act on the tracker or the git host: it checks what exists and tells the human what to create ([ADR-PIA-022](ADR-PIA-022%20-%20A%20setup%20skill%20configures%20a%20project%20with%20the%20human.md)). That rule goes beyond what [ADR-PIA-015](ADR-PIA-015%20-%20Agents%20act%20only%20within%20what%20the%20human%20has%20approved.md) asks of agents, which is to act only within what the human approves, and ADR-PIA-022 gives no reason for the difference.

Some systems need an object to exist before the roles can use it. On GitHub issues a label must be created in the repository before it can be assigned: `gh issue edit --add-label` fails on a label that does not exist. A project whose states or risk levels are labels cannot start until they exist, and the setup is the moment when the human goes through what the project needs.

## Decision
The `setup` skill creates on the tracker and on the git host what the project needs and is missing, each creation only after the human has explicitly approved it.

- **The profile declares how:** each creation the setup can make is a command in the setup section of the profile. Where a profile has no command for something, the setup tells the human what to create by hand, as before.
- **The rest of ADR-PIA-022 holds:** the phases, writing the project files only after the human's approval, changing the folder only when it can no longer be put off, reviewing a project already set up.

## Consequences
- The rationale point B-3 changes: the setup no longer only checks the tracker and the git host.
- `plugin/skills/setup/SKILL.md` changes: it proposes the missing objects, asks the approval for each one, and runs the creation command of the profile. Who changes it: the work on the GitHub tracker profile.
- The profiles may add creation commands to their setup section. The Jira profile has none: workflow states are still created by hand. The GitHub tracker profile, to be written, declares the creation of the labels.
- Projects already set up do not change: their files keep working, and nothing is created on their tracker until the setup is run again.
