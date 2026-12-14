<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/pianola-logo-dark.svg">
  <img src="docs/images/pianola-logo-light.svg" alt="Pianola" width="280">
</picture>

# Pianola

A Claude Code plugin that takes the issues of a project from "ready" to "merged". Four parts do the work, each in its own context: a coordinator, an issue manager for each issue, a developer and a reviewer.

Website and documentation: [pianola.dev](https://pianola.dev)

Status: work in progress. The flow has been run end to end on test projects.

## What it contains

The plugin lives in the `plugin/` folder, which is all that is distributed to whoever installs it. The rest of the repository (`docs/`, `AGENTS.md`, `.claude/`) is for whoever develops the plugin.

- **`coordinate`** (skill, started with `play`): runs in your own session. It chooses which ready issues to start, launches an issue manager for each, brings to you the pull requests that need your test and the questions of the agents, and decides the order of the merges. It does not follow the steps of an issue, and it does not write or review code.
- **`setup`** (skill): runs in your own session, in the project to set up. It looks at the project, proposes the tracker and the git host it uses, checks the tools they need, and goes through the configuration with you, up to the two project files. On a project that is already set up, it reviews the existing files with you.
- **`issue-manager`** (agent): follows one issue until it is concluded. It launches the developer and the reviewer as subagents, checks what they report against the facts, prepares the workspace for your test, merges the approved pull request when the coordinator gives it the merge turn, and checks the cleanup after the merge.
- **`developer`** (agent): takes one issue to a pull request with tests. It also addresses a review, brings the branch up to date and cleans up its workspace after the merge.
- **`reviewer`** (agent): checks a pull request against its issue and the project's rules, writes its report on the pull request, and sets the state of the issue. It also re-checks after the fixes.
- **`protocol/`**: documents shared by the agents: the project files and the schema of the config file, the comments, the issue states, the risk levels, the final reports and the safety rules.
- **`trackers/` and `git_hosts/`**: profiles with the default commands and the rendering rules of each tracker (`jira`, `github-issues`) and of each git host (`github`).

## How a project configures it

Everything that changes from project to project is in two files, in the folder `.pianola/` at the root of the project:

- `config.yaml` holds values and commands, such as how to read an issue, how a workspace is created, the names of the states and the model of each agent. Every key is described in `protocol/config.schema.json`.
- `rules.md` holds the project's rules in words, in sections: "All agents", "Coordinator", "Issue manager", "Developer", "Reviewer" and "Risk".

A key that the project does not set takes the default of the tracker or git host profile, or of `protocol/config.default.yaml`. `protocol/project-file.md` explains the two files and lists the placeholders used in the commands.

## Requirements

- `git`
- `gh`, the GitHub command line, and `openssl`, for the GitHub git host profile and the GitHub Issues tracker profile
- Python 3.9 or later, for the scripts of the plugin: the one that the issue managers use to merge, the one of the Jira profile, which talks with the REST API of Jira, and the one of the GitHub profile, which runs `gh` and `git` as a GitHub App
- for the Jira profile, a Jira account with an API token, given to the factory in `.pianola/local/jira.json` (see `plugin/trackers/jira.md`)
- for the GitHub git host profile, and for the GitHub Issues tracker profile, which uses the same App, a GitHub App registered by the setup on the account that owns the repository, with its files in `~/.config/pianola/github/<account>/` (see `plugin/git_hosts/github.md`)
- `uv`, optional: with it, the coordinator validates `config.yaml` when it starts

## Install

Register the marketplace, which is this repository, then install the plugin at user scope:

```powershell
claude plugin marketplace add <path-to-this-repository>
```

```powershell
claude plugin install pianola@pianola --scope user
```

From GitHub, in a Claude Code session:

```
/plugin marketplace add pianola-ai/pianola
/plugin install pianola@pianola
```

To pick up a new commit, update the marketplace and the plugin, then open a new session:

```powershell
claude plugin marketplace update pianola
```

```powershell
claude plugin update pianola@pianola
```

## Set up a project

In the project, run:

```
/pianola:setup
```

The setup asks before every change, and writes nothing until you approve the two files. It does not commit them. On the tracker and on the git host it creates what is missing only when the profile has a command for it and you approve each creation, such as the labels of GitHub issues; for the rest it tells you what to create, such as missing workflow states in Jira or the remote repository.

To set up a project by hand instead, copy `plugin/examples/config.yaml` and `plugin/examples/rules.md` into `.pianola/`, keep the keys you need and change their values. `protocol/project-file.md` explains the two files. With `uv`, validate the config file:

```
uv run <plugin folder>/scripts/validate-config.py .pianola/config.yaml
```

## Use

In a project that has its `.pianola/config.yaml` and `.pianola/rules.md` (see "Set up a project"):

```
/pianola:play
```

Pass issue references to work only on those: `/pianola:play XXX-24 XXX-25`. If you only ask which issue is next, the coordinator answers and asks whether to start.

## License
Pianola is released under the [Apache License 2.0](LICENSE).
