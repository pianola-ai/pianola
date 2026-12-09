# ADR-PIA-049 - The setup run again starts from a diagnosis of the project
- **Status:** Accepted
- **Date:** 2026-12-09
- **Relations:** none

## Context
The setup writes the project files with the human ([ADR-PIA-022](ADR-PIA-022%20-%20A%20setup%20skill%20configures%20a%20project%20with%20the%20human.md)) and upgrades a project set up with an earlier version ([ADR-PIA-048](ADR-PIA-048%20-%20The%20plugin%20has%20a%20version%20and%20the%20setup%20upgrades%20the%20projects%20set%20up%20with%20an%20earlier%20one.md)). The coordinator sends the human to the setup when the version of the project is not compatible or when the account of the tracker or of the git host does not work ([ADR-PIA-045](ADR-PIA-045%20-%20The%20coordinator%20checks%20the%20account%20of%20the%20tracker%20when%20it%20starts.md)). Run again, the setup could only review every group of keys, so fixing one credential or applying one upgrade meant confirming again everything that worked.

## Decision
Run again on a project already set up, the setup first diagnoses it, only reading: version, validity of the config file and keys the schema does not know, requirements, accounts, access to the project and to the repository, states and labels on the tracker. It shows the result, proposes to fix the problems or, if there are none, to upgrade the project, and goes only through the groups that the chosen action needs. Changing one group, reviewing everything and leaving the project as it is stay available.

The diagnosis is a section of the setup, not a skill of its own: no use of it outside the setup is known yet.

When the coordinator stops at start for the version or for an account, it offers to run the setup in the same session; the setup diagnoses the project again by itself.

## Consequences
- `plugin/skills/setup/SKILL.md`: the section on setting up a project again starts from the diagnosis; a key the schema does not know becomes a problem to fix, with a proposal to rename or remove it.
- `plugin/skills/coordinate/SKILL.md`: when it stops for the version or for an account, it offers to run the setup.
- The projects already set up need no change.
