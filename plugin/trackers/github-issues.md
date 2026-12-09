# GitHub Issues tracker profile

The issues are the GitHub issues of the repository of the project. The reference of an issue, `{key}`, is its number without `#`, for example `12`. The commands run in the folder of the project or of a workspace, where `gh` works out the repository from the git remote.

The factory acts on the issues as the GitHub App of the developer that the GitHub git host profile uses, `git_hosts/github.md`: the script `{plugin}/scripts/github` runs `gh` with the token of the App, so comments, labels and transitions are written by its bot and not by the account `gh` may be logged in with (see "Credentials").

The states of the issues are labels: each value of `workflow.status` is the name of a label, and an issue carries one of them at a time. An issue in the state `done` is also closed.

Default commands, used when the config file does not set the key. `<github>` stands for `python3 {plugin}/scripts/github`, written out in full in the config file:

| Key | Default |
|-----|---------|
| `tracker.identity` | `<github> identity`: it prints the bot, and fails when the App is not set up or cannot see the repository of `origin` |
| `tracker.issue.read` | `<github> gh issue view {key} --json number,title,state,labels,body` |
| `tracker.issue.add_dependency` | `<github> gh api -X POST repos/:owner/:repo/issues/{blocked}/dependencies/blocked_by -F issue_id=$(<github> gh api repos/:owner/:repo/issues/{blocker} --jq .id)` (verified on 2026-12-04 with gh 2.78.0: the API wants the internal id of the issue that blocks, not its number) |
| `tracker.issue.list.blocked_by` | `<github> gh api repos/:owner/:repo/issues/{key}/dependencies/blocked_by --jq '[.[] \| select(.state == "open") \| {number, title, state}]'` (without the backslashes, which only escape the table; verified on 2026-12-04: it prints `[]` once the issues that block are closed) |
| `tracker.issue.list.human_needed` | `<github> gh issue list --state open --label "{label}" --json number,title,labels` (verified on 2026-12-07: the list sees a label added or removed only after a few seconds) |
| `tracker.issue_comment.create` | `<github> gh issue comment {key} --body-file {file}` (verified on 2026-12-04: the body is published as markdown) |
| `tracker.issue_comment.list.all` | `<github> gh issue view {key} --json comments` |
| `tracker.issue_label.add` | `<github> gh issue edit {key} --add-label "{label}"` (the other labels stay, as verified for `tracker.issue_label.replace`) |
| `tracker.issue_label.replace` | `<github> gh issue edit {key} --remove-label "{from}" --add-label "{to}"` (verified on 2026-12-04: the other labels stay) |
| `tracker.issue_label.remove` | `<github> gh issue edit {key} --remove-label "{label}"` (verified on 2026-12-07) |

## Requirements

| Tool | Installed | Authenticated | How to install |
|------|-----------|---------------|----------------|
| `gh`, the GitHub command line | `gh --version` | not needed: it acts with the token of the App | https://cli.github.com/ |
| `python3`, 3.9 or later | `python3 --version` | not checked here: the App is set up and checked at the end of the configuration, see "Credentials" in "Setup" | https://www.python.org/downloads/ |
| `openssl` | `openssl version` | not needed | it comes with macOS and most Linux systems; on Windows, with Git for Windows |

## Credentials
The same GitHub App as the GitHub git host profile, registered on the account that owns the repository: its files and how the script uses them are in the section "Credentials" of `git_hosts/github.md`. The App asks for the permission to write issues, which covers their comments and labels.

## How comments are written

- Comments render markdown: the author is written in bold, `**[Developer]** <type>: ...`, and a URL is a markdown link.

## Pull requests and GitHub issues

- Refer to the issue in the pull request with `Refs #{key}`. Never write `Closes #{key}`, `Fixes #{key}` or another closing keyword, in a pull request or in a commit: GitHub would close the issue at the merge, and only the transition to `done` closes it.

## Setup

Used by the setup skill. `<github>` is written out in full, as in the defaults. `<labels>` is the list of the seven labels confirmed for `workflow.status`, separated by commas; `<label of X>` is the label confirmed for the state `X`.

| Need | Command or value |
|------|------------------|
| Credentials | the same row of the section "Setup" of `git_hosts/github.md`. When the git host of the project is GitHub too, the App is set up once, for both profiles |
| Access to the project | `<github> gh repo view --json nameWithOwner,hasIssuesEnabled`: `hasIssuesEnabled` must be `true` |
| Labels of the repository, as candidates for `workflow.status` | `<github> gh label list --json name --limit 200` |
| Creating a missing label, after the human's approval | `<github> gh label create "<label>"` (verified on 2026-12-04: it exits with 0 and changes nothing when the label already exists) |
| `workflow.status`, proposed | `status:ready`, `status:in-progress`, `status:in-review`, `status:changes-requested`, `status:human-review`, `status:ready-to-merge`, `status:done` |
| `tracker.issue.url` | `https://github.com/<owner>/<repository>/issues/{key}` |
| `tracker.issue.transition`, proposed | `<github> gh issue edit {key} --remove-label "<labels>" --add-label "{status}" && { [ "{status}" != "<label of done>" ] \|\| <github> gh issue close {key}; }` (without the backslashes, which only escape the table; verified on 2026-12-04: labels to remove that the issue does not carry are ignored, the label added wins over the same label removed, and only the transition to `done` closes the issue) |
| `tracker.issue.list.ready`, proposed | `<github> gh issue list --state open --label "<label of ready>" --json number,title,labels` (verified on 2026-12-04) |
| `tracker.issue.list.started`, proposed | `<github> gh issue list --state open --json number,title,labels --jq '[.[] \| select(any(.labels[].name; IN("<label of in_progress>", "<label of in_review>", "<label of changes_requested>", "<label of human_review>", "<label of ready_to_merge>")))]'` (without the backslashes) |
| `tracker.issue.create`, proposed | `<github> gh issue create --title "{summary}" --body-file {file} --label "{label}" --label "<label of ready>"` (it prints the URL of the issue, which ends with its number) |
| Risk labels | created like the labels of the states, after the human's approval |
