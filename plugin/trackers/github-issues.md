# GitHub Issues tracker profile

The issues are the GitHub issues of the repository of the project. The reference of an issue, `{key}`, is its number without `#`, for example `12`. The commands run in the folder of the project or of a workspace, where `gh` works out the repository from the git remote.

The states of the issues are labels: each value of `workflow.status` is the name of a label, and an issue carries one of them at a time. An issue in the state `done` is also closed.

Default commands, used when the config file does not set the key:

| Key | Default |
|-----|---------|
| `tracker.identity` | `gh api user --jq .login` |
| `tracker.issue.read` | `gh issue view {key} --json number,title,state,labels,body` |
| `tracker.issue.add_dependency` | `gh api -X POST repos/:owner/:repo/issues/{blocked}/dependencies/blocked_by -F issue_id=$(gh api repos/:owner/:repo/issues/{blocker} --jq .id)` (verified on 2026-12-04 with gh 2.78.0: the API wants the internal id of the issue that blocks, not its number) |
| `tracker.issue.list.blocked_by` | `gh api repos/:owner/:repo/issues/{key}/dependencies/blocked_by --jq '[.[] \| select(.state == "open") \| {number, title, state}]'` (without the backslashes, which only escape the table; verified on 2026-12-04: it prints `[]` once the issues that block are closed) |
| `tracker.issue.list.human_needed` | `gh issue list --state open --label "{label}" --json number,title,labels` (verified on 2026-12-07: the list sees a label added or removed only after a few seconds) |
| `tracker.issue_comment.create` | `gh issue comment {key} --body-file {file}` (verified on 2026-12-04: the body is published as markdown) |
| `tracker.issue_comment.list.all` | `gh issue view {key} --json comments` |
| `tracker.issue_label.add` | `gh issue edit {key} --add-label "{label}"` (the other labels stay, as verified for `tracker.issue_label.replace`) |
| `tracker.issue_label.replace` | `gh issue edit {key} --remove-label "{from}" --add-label "{to}"` (verified on 2026-12-04: the other labels stay) |
| `tracker.issue_label.remove` | `gh issue edit {key} --remove-label "{label}"` (verified on 2026-12-07) |

## Requirements

| Tool | Installed | Authenticated | How to install |
|------|-----------|---------------|----------------|
| `gh`, the GitHub command line | `gh --version` | `gh auth status` | https://cli.github.com/; authenticate with `gh auth login` |

## How comments are written

- Comments render markdown: the author is written in bold, `**[Developer]** <type>: ...`, and a URL is a markdown link.

## Pull requests and GitHub issues

- Refer to the issue in the pull request with `Refs #{key}`. Never write `Closes #{key}`, `Fixes #{key}` or another closing keyword, in a pull request or in a commit: GitHub would close the issue at the merge, and only the transition to `done` closes it.

## Setup

Used by the setup skill. `<labels>` is the list of the seven labels confirmed for `workflow.status`, separated by commas; `<label of X>` is the label confirmed for the state `X`.

| Need | Command or value |
|------|------------------|
| Access to the project | `gh repo view --json nameWithOwner,hasIssuesEnabled`: `hasIssuesEnabled` must be `true` |
| Labels of the repository, as candidates for `workflow.status` | `gh label list --json name --limit 200` |
| Creating a missing label, after the human's approval | `gh label create "<label>"` (verified on 2026-12-04: it exits with 0 and changes nothing when the label already exists) |
| `workflow.status`, proposed | `status:ready`, `status:in-progress`, `status:in-review`, `status:changes-requested`, `status:human-review`, `status:ready-to-merge`, `status:done` |
| `tracker.issue.url` | `https://github.com/<owner>/<repository>/issues/{key}` |
| `tracker.issue.transition`, proposed | `gh issue edit {key} --remove-label "<labels>" --add-label "{status}" && { [ "{status}" != "<label of done>" ] \|\| gh issue close {key}; }` (without the backslashes, which only escape the table; verified on 2026-12-04: labels to remove that the issue does not carry are ignored, the label added wins over the same label removed, and only the transition to `done` closes the issue) |
| `tracker.issue.list.ready`, proposed | `gh issue list --state open --label "<label of ready>" --json number,title,labels` (verified on 2026-12-04) |
| `tracker.issue.list.started`, proposed | `gh issue list --state open --json number,title,labels --jq '[.[] \| select(any(.labels[].name; IN("<label of in_progress>", "<label of in_review>", "<label of changes_requested>", "<label of human_review>", "<label of ready_to_merge>")))]'` (without the backslashes) |
| `tracker.issue.create`, proposed | `gh issue create --title "{summary}" --body-file {file} --label "{label}" --label "<label of ready>"` (it prints the URL of the issue, which ends with its number) |
| Risk labels | created like the labels of the states, after the human's approval |
