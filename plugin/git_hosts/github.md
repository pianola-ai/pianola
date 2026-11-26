# GitHub git host profile

Default commands, used when the config file does not set the key:

| Key | Default |
|-----|---------|
| `git_host.create` | `gh pr create --title "{title}" --body-file {file}` |
| `git_host.add_comment` | `gh pr comment {pr} --body-file {file}` |
| `git_host.read` | `gh pr view {pr} --comments` |
| `git_host.diff` | `gh pr diff {pr}` |
| `git_host.checks` | `gh pr checks {pr}` |
| `git_host.files` | `gh pr diff {pr} --name-only` |

Comments and descriptions of a pull request render markdown: the author of a comment is written in bold, `**[Developer]** <type>: ...`.

## Requirements

| Tool | Installed | Authenticated | How to install |
|------|-----------|---------------|----------------|
| `gh`, the GitHub command line | `gh --version` | `gh auth status` | https://cli.github.com/; authenticate with `gh auth login` |

## Setup

Used by the setup skill.

| Need | Command or value |
|------|------------------|
| Access to the repository | `gh repo view --json nameWithOwner`, run in the repository (verified on 2026-11-26) |
| `git_host.merge`, proposed | `gh pr merge {pr} --merge` |
