# issue-workflow

A Claude Code plugin that takes the issues of a project from "ready" to "merged". Three parts do the work, each in its own context: a coordinator, a developer and a reviewer.

Status: draft. The parts have been written and reviewed on paper, and the flow has not been run end to end yet.

## What it contains

The plugin lives in the `plugin/` folder, which is all that is distributed to whoever installs it. The rest of the repository (`docs/`, `AGENTS.md`, `.claude/`) is for whoever develops the plugin.

- **`coordinate`** (skill): runs in your own session. It chooses which ready issues to start, launches the developer and the reviewer as subagents, checks what they report against the facts, brings to you the pull requests that need your test, merges the approved ones once their automated checks pass, and checks the cleanup after each merge. It does not write or review code.
- **`setup`** (skill): runs in your own session, in the project to set up. It looks at the project, proposes the tracker and the git host it uses, checks the tools they need, and goes through the configuration with you, up to the two project files. On a project that is already set up, it reviews the existing files with you.
- **`developer`** (agent): takes one issue to a pull request with tests. It also addresses a review and cleans up its workspace after the merge.
- **`reviewer`** (agent): checks a pull request against its issue and the project's rules, writes its report on the pull request, and sets the state of the issue. It also re-checks after the fixes.
- **`protocol/`**: documents shared by the agents: the project files and the schema of the config file, the comments, the issue states, the risk levels, the final reports and the safety rules.
- **`trackers/` and `git_hosts/`**: profiles with the default commands and the rendering rules of a tracker (Jira) and of a git host (GitHub).

## How a project configures it

Everything that changes from project to project is in two files, in the folder `.software-factory/` at the root of the project:

- `config.yaml` holds values and commands, such as how to read an issue, how a workspace is created, the names of the states and the model of each agent. Every key is described in `protocol/config.schema.json`.
- `rules.md` holds the project's rules in words, in sections: "All agents", "Coordinator", "Developer", "Reviewer" and "Risk".

A key that the project does not set takes the default of the tracker or git host profile. `protocol/project-file.md` explains the two files and lists the placeholders used in the commands.

## Requirements

- `git`
- `gh`, the GitHub command line, for the GitHub profile
- `acli`, the Atlassian command line, for the Jira profile
- `uv`, optional: with it, the coordinator validates `config.yaml` when it starts

## Install

Register the marketplace, which is this repository, then install the plugin at user scope:

```powershell
claude plugin marketplace add <path-to-this-repository>
```

```powershell
claude plugin install issue-workflow@software-factory --scope user
```

From GitHub, in a Claude Code session:

```
/plugin marketplace add sakamura-ai/software-factory
/plugin install issue-workflow@software-factory
```

To pick up a new commit, update the marketplace and the plugin, then open a new session:

```powershell
claude plugin marketplace update software-factory
```

```powershell
claude plugin update issue-workflow@software-factory
```

## Set up a project

In the project, run:

```
/issue-workflow:setup
```

The setup asks before every change, and writes nothing until you approve the two files. It does not commit them, and it does not create anything on the tracker or on the git host: it tells you what to create, such as missing workflow states or the remote repository.

To set up a project by hand instead, copy `plugin/examples/config.yaml` and `plugin/examples/rules.md` into `.software-factory/`, keep the keys you need and change their values. `protocol/project-file.md` explains the two files. With `uv`, validate the config file:

```
uv run <plugin folder>/scripts/validate-config.py .software-factory/config.yaml
```

## Use

In a project that has its `.software-factory/config.yaml` and `.software-factory/rules.md` (see "Set up a project"):

```
/issue-workflow:coordinate
```

Pass issue references to work only on those: `/issue-workflow:coordinate XXX-24 XXX-25`. If you only ask which issue is next, the coordinator answers and asks whether to start.
