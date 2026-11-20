# issue-workflow

Mock plugin for Claude Code. It checks how plugins are installed and how a coordinator, a developer and a reviewer work in separate contexts.

## Components

- `coordinator` agent: reads the issue state and launches the developer or the reviewer.
- `developer` agent: executes a trivial task and writes `dev-report.md`.
- `reviewer` agent: randomly approves or requests changes, writing `review.md`.
- `coordinate-issue` skill: slash command that launches the coordinator.

The agents exchange information only through files in `.mock-workflow/issue-<id>/`.

## Install locally (CLI and desktop app)

Register the marketplace (this folder):

```powershell
claude plugin marketplace add <path-to-this-repository>
```

Install the plugin at user scope:

```powershell
claude plugin install issue-workflow@software-factory --scope user
```

## Quick test with the CLI only

```powershell
claude --plugin-dir <path-to-this-repository>
```

After editing files, run `/reload-plugins` in the session.

## Install from GitHub

```
/plugin marketplace add sakamura-ai/software-factory
/plugin install issue-workflow@software-factory
```

## Use

```
/issue-workflow:coordinate-issue 1
```

Expected result: a sequence of statuses (`IN_DEVELOPMENT`, `IN_REVIEW`, possibly `CHANGES_REQUESTED` again) ending in `DONE` or `DONE_FORCED`.
