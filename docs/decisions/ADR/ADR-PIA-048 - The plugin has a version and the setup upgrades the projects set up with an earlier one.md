# ADR-PIA-048 - The plugin has a version and the setup upgrades the projects set up with an earlier one
- **Status:** Accepted
- **Date:** 2026-12-09
- **Relations:** none
- **See:** [AGENTS.md](../../../AGENTS.md)

## Context
A project writes in its config file the commands of the tracker and of the git host ([ADR-PIA-005](ADR-PIA-005%20-%20Profiles%20give%20the%20defaults%20of%20each%20tracker%20and%20pull%20request%20host.md)), and the setup writes them with the human ([ADR-PIA-022](ADR-PIA-022%20-%20A%20setup%20skill%20configures%20a%20project%20with%20the%20human.md)). When the plugin changes a profile, a command written earlier keeps doing what it did: a `gh` command written by hand acts with the developer's account instead of the account configured for the factory ([ADR-PIA-046](ADR-PIA-046%20-%20The%20roles%20act%20on%20the%20git%20host%20with%20the%20account%20configured%20for%20the%20factory.md)), and a renamed profile leaves the project without one. Nothing tells the project or the human that the plugin has changed.

The plugin holds nothing tied to one harness besides the manifest that distributes it, so its version cannot live in the manifest.

## Decision
- **Version of the plugin:** `plugin/VERSION`, as `MAJOR.MINOR.PATCH` from 0.1.0, with a git tag `v<version>` for each release. While the version is `0.x`, a change that a project must follow raises the minor number.
- **Version of the project:** the key `version` of the config file, written only by the setup: the version the project was last set up or upgraded with. A project without it was set up before 0.1.0.
- **Changes:** `plugin/CHANGELOG.md`, one section for each version. A version that a project must follow has a section "Upgrading", which says for each change what changes, why it matters for a project, how to recognize a touched project and what to propose.
- **Upgrade:** setting up a project again, the setup applies the sections "Upgrading" of the versions after the one of the project, and the human decides each change as any other key.
- **Check at start:** the coordinator compares the two versions. It stops when the key is missing, when the project is behind with a version that is not compatible, or when the project is ahead of the plugin; it only tells the human when the project is behind with a compatible version.

A diff between the config file and the defaults of the profiles was not chosen: it shows which values differ, not which differences matter nor why.

## Consequences
- `plugin/VERSION` and `plugin/CHANGELOG.md` are new; the first version, 0.1.0, has the sections "Upgrading" of the changes to the Jira profile, to the GitHub profile and to the name of the GitHub Issues tracker profile.
- `plugin/protocol/config.schema.json` and `plugin/examples/config.yaml` have the key `version`.
- `plugin/skills/setup/SKILL.md` writes `version` and applies the sections "Upgrading"; its rule on commands of tools a profile no longer requires is removed, because the changelog covers those cases.
- `plugin/skills/coordinate/SKILL.md` checks the version at start.
- `AGENTS.md` says how a change adds its entry and how a version is released; the workflow `.github/workflows/release.yml`, started by hand, works out the version from the changelog, tags it and publishes the GitHub release, and `checks/version.py` checks that the tag, `plugin/VERSION` and the changelog agree.
- Every project set up before this decision has no key `version`: its coordinator stops until the setup is run again.
