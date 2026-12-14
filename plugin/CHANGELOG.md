# Changelog
The changes of each version of Pianola. The version of the plugin is in `VERSION`, and a project records in the key `version` of `.pianola/config.yaml` the version it was last set up with.

A version has the sections "Added", "Changed" and "Fixed" for people, and a section "Upgrading" when it changes something that a project set up with an earlier version must change too. The setup skill reads the sections "Upgrading" of the versions after the one of the project, and applies them with the human. Each change in "Upgrading" says:
- **What changes:** the change in the plugin.
- **Why it matters:** what goes wrong, or what keeps working in the old way, in a project that is not upgraded.
- **How to recognize it:** where to look in `.pianola/config.yaml`, in `.pianola/rules.md` or in the project, to see whether the project is touched.
- **What to propose:** the change to propose to the human.

Changes not released yet go under "Unreleased", at the top. While the version is `0.x`, a change that needs a section "Upgrading" raises the minor number, and any other change raises the patch number.

## Unreleased

### Added
- The plugin is released under the Apache License 2.0: its folder holds `LICENSE` and `NOTICE`, and the manifest names the license.
- The command `/pianola:play` starts the coordinator; `/pianola:coordinate` keeps working.

## 0.2.0

### Changed
- The GitHub Issues tracker profile acts on the issues as the GitHub App of the GitHub git host profile, through `scripts/github`; `gh` no longer needs to be logged in.

### Upgrading

#### The GitHub Issues tracker profile acts as the GitHub App
- **What changes:** the commands of the profile `github-issues` run `gh` through `python3 {plugin}/scripts/github gh`, with the token of the GitHub App of the account that owns the repository, and `tracker.identity` is `python3 {plugin}/scripts/github identity`.
- **Why it matters:** a command written in the config file that runs `gh` directly keeps acting with the developer's own account: the comments, the labels and the transitions of the issues look like the developer's.
- **How to recognize it:** `tracker.kind` is `github-issues`, and a key `tracker.*` runs `gh` without `scripts/github`, as the proposed `tracker.issue.transition`, `tracker.issue.list.ready`, `tracker.issue.list.started` and `tracker.issue.create` do when written by an earlier setup; or the GitHub App of the account of the remote `origin` is not registered yet, which `tracker.identity` shows when it fails.
- **What to propose:** for each such key, the same command with every `gh` run through `python3 {plugin}/scripts/github gh`, nested commands included, or no key where the profile has a default; register the GitHub App as the row "Credentials" of the section "Setup" of the profile says.

## 0.1.1

### Changed
- The setup, run again on a project already set up, starts from a diagnosis of the project: version, validity of the config file, requirements, accounts, access, states and labels. It proposes to fix what does not work or to upgrade the project, and goes only through the groups that need it; reviewing everything is one of the choices.
- When the coordinator stops at start for the version of the project or for an account, it offers to run the setup in the same session.

## 0.1.0
The first numbered version.

### Added
- The plugin has a version, in `VERSION`, and a project records the version it was set up with in the key `version` of the config file.
- The coordinator compares the version of the project with the version of the plugin when it starts.
- The setup skill upgrades a project set up with an earlier version, with the sections "Upgrading" of this file.
- The Jira profile acts on Jira with the script `scripts/jira` and the credentials of the developer in `.pianola/local/jira.json`.
- The GitHub profile acts on GitHub as a GitHub App of the developer's account, with the script `scripts/github`.

### Changed
- The tracker profile of GitHub Issues is named `github-issues`.

### Upgrading
A project with no key `version` was set up before this version: every change below applies to it.

#### The Jira profile no longer uses `acli`
- **What changes:** the commands of the Jira profile call `python3 {plugin}/scripts/jira`, with the new keys `tracker.site` and `tracker.cloud_id`, and with the credentials of the developer in `.pianola/local/jira.json`. `acli` is no longer a requirement.
- **Why it matters:** a command written in the config file that runs `acli` acts with the account `acli` is logged in with, not with the credentials of the factory, and stops working where `acli` is not installed. Without `tracker.site` and `tracker.cloud_id` the default commands of the profile do not run.
- **How to recognize it:** `tracker.kind` is `jira`, and a key `tracker.*` runs `acli`, or `tracker.site` or `tracker.cloud_id` is missing, or `.pianola/local/jira.json` does not exist.
- **What to propose:** remove each key that runs `acli`, so that it takes the default of the profile, or replace it with the command the section "Setup" of the profile proposes; set `tracker.site` and `tracker.cloud_id` as the section "Setup" says; set up the credentials as its row "Credentials" says.

#### The GitHub profile acts as a GitHub App
- **What changes:** the commands of the GitHub profile run `gh` and `git` through `python3 {plugin}/scripts/github`, which acts as the GitHub App the developer registers for the account that owns the repository. The keys `git_host.identity` and `git_host.git` are new.
- **Why it matters:** a command written in the config file that runs `gh` directly, such as `git_host.pr.merge`, keeps acting with the developer's own account: the pull requests, the comments and the merges look like the developer's, and the reviewer cannot tell them from the factory's.
- **How to recognize it:** `git_host.kind` is `github`, and a key `git_host.*` runs `gh` without `scripts/github`; or the GitHub App of the account of the remote `origin` is not registered yet, which `git_host.identity` shows when it fails.
- **What to propose:** for each such key, the same command through `python3 {plugin}/scripts/github gh`, or no key, so that it takes the default of the profile; register the GitHub App as the row "Credentials" of the section "Setup" of the profile says.

#### The tracker profile `github` is named `github-issues`
- **What changes:** the profile of the issues of GitHub is `trackers/github-issues.md`.
- **Why it matters:** with `tracker.kind: github` the roles find no tracker profile, and the project does not start.
- **How to recognize it:** `tracker.kind` is `github`.
- **What to propose:** set `tracker.kind` to `github-issues`.
