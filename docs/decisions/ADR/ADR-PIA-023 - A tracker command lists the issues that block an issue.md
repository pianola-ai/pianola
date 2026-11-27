# ADR-PIA-023 - A tracker command lists the issues that block an issue
- **Status:** Accepted
- **Date:** 2026-11-27
- **Relations:** none
- **See:** none

## Context
An issue can be blocked by other issues: for example, by [ADR-PIA-020](ADR-PIA-020%20-%20An%20environment%20problem%20leaves%20the%20issue%20ready%20and%20opens%20a%20new%20issue%20in%20ready.md), the issue that fixes an environment problem blocks the issue that found it, and the developer must not start a blocked issue. By [ADR-PIA-005](ADR-PIA-005%20-%20Profiles%20give%20the%20defaults%20of%20each%20tracker%20and%20pull%20request%20host.md), the tracker is reached through commands of the config file, with defaults in its profile.

How to recognize a blocked issue was a sentence that the developer applied to the data printed when reading the issue. That makes the result depend on the agent's interpretation, and the command that reads the issue must include the fields the sentence relies on.

## Decision
The config file has a command, `tracker.issue.list.blocked_by`, that lists the issues that block an issue and are not done yet, and prints an empty list when there are none. An issue counts as done when its status belongs to a final category of the tracker. The developer runs the command before starting the work, and does not start when the list is not empty.

## Consequences
- `plugin/protocol/config.schema.json` describes the key as a command, `plugin/trackers/jira.md` gives its default, and `plugin/agents/developer.md` runs it: changed together with the decision, in the reorganization of the keys of the `tracker` section.
- A project that set the old key `tracker.blocked_by` must replace it: the old key no longer validates, and its value was a sentence, not a command.
- A tracker profile added later must give a default for the command, or the projects that use it must set it.
- An issue in a final status other than `workflow.status.done`, such as one closed as not to be done, no longer blocks.
