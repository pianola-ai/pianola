# GitHub git host profile

Default commands, used when the config file does not set the key:

| Key | Default |
|-----|---------|
| `git_host.pr.create` | `gh pr create --title "{title}" --body-file {file}` |
| `git_host.pr.update` | `gh pr edit {pr} --title "{title}" --body-file {file}` |
| `git_host.pr.read` | `gh pr view {pr}` (verified on 2026-11-27: it prints the pull request and its state, without the comments) |
| `git_host.pr.diff` | `gh pr diff {pr}` |
| `git_host.pr.checks` | `gh pr checks {pr}` (its exit codes are the ones the schema asks for; without checks it exits with 1) |
| `git_host.pr.checks_count` | `gh pr view {pr} --json statusCheckRollup --jq ".statusCheckRollup \| length"` (without the backslash, which only escapes the table; verified on 2026-12-02: it prints 0 without checks) |
| `git_host.pr.files` | `gh pr diff {pr} --name-only` |
| `git_host.commit.checks` | `gh run list --commit {commit}` (it lists the GitHub Actions runs only) |
| `git_host.pr_comment.create` | `gh pr comment {pr} --body-file {file}` |
| `git_host.pr_comment.list.all` | `gh pr view {pr} --comments` (verified on 2026-11-27: it prints only the comments, without the title and the description of the pull request) |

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
| Merge methods the repository allows | `gh repo view --json squashMergeAllowed,mergeCommitAllowed,rebaseMergeAllowed`, run in the repository (verified on 2026-12-02) |
| Protection to recommend for the base branch | the rule "Require branches to be up to date before merging", or a merge queue: the human sets it in the repository |
| `git_host.pr.merge`, proposed | `gh pr merge {pr} --squash` |
| `git_host.pr.merge`, proposed when the repository does not allow squash merges | `gh pr merge {pr} --merge` |
