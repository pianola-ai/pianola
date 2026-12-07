# Jira tracker profile

Default commands, used when the config file does not set the key:

| Key | Default |
|-----|---------|
| `tracker.issue.read` | `acli jira workitem view {key} --fields "summary,status,labels,parent,issuelinks,description" --json` |
| `tracker.issue.transition` | `acli jira workitem transition --key {key} --status "{status}" --yes` |
| `tracker.issue.add_dependency` | `acli jira workitem link create --out {blocked} --in {blocker} --type Blocks --yes` (verified on 2026-11-26 with acli 1.3.41 by reading the `issuelinks` of the issues: `--in` is the issue that blocks, `--out` the one that is blocked. The confirmation message of acli prints the opposite direction: ignore it, and read the direction from the `issuelinks` of the blocked issue) |
| `tracker.issue.list.blocked_by` | `acli jira workitem search --jql 'issue in linkedIssues({key}, "is blocked by") AND statusCategory != Done' --fields "key,status,summary" --json` (verified on 2026-11-27: `"is blocked by"` returns the issues that block `{key}`, and the output is `[]` when they are all done) |
| `tracker.issue_comment.create` | `acli jira workitem comment create --key {key} --body-file {file}` |
| `tracker.issue_comment.list.all` | `acli jira workitem comment list --key {key} --json` |
| `tracker.issue_label.add` | `acli jira workitem edit --key {key} --labels "{label}" --yes` (`--labels` adds to the existing labels, as verified for `tracker.issue_label.replace`) |
| `tracker.issue_label.replace` | `acli jira workitem edit --key {key} --remove-labels "{from}" --labels "{to}" --yes` (verified on 2026-11-23 on a test issue: `--labels` adds to the existing labels, it does not replace them) |
| `tracker.issue_label.remove` | `acli jira workitem edit --key {key} --remove-labels "{label}" --yes` (verified on 2026-12-07: the other labels stay) |

## Requirements

| Tool | Installed | Authenticated | How to install |
|------|-----------|---------------|----------------|
| `acli`, the Atlassian command line | `acli --version` | `acli jira auth status`, which also shows the Jira site of the account | https://developer.atlassian.com/cloud/acli/guides/install-macos/, and the `install-linux` and `install-windows` guides next to it; authenticate with `acli jira auth login` |

## How comments are written

- A comment in a Jira issue is plain text: do not use bold or other markdown, because the markers would stay visible. The author is written `[Developer] <type>: ...` without bold.
- A URL in plain text is not clickable. When a comment contains a URL, such as the pull request, write the body file in ADF, with the link text and the address in a `link` mark:

```json
{"version":1,"type":"doc","content":[{"type":"paragraph","content":[
  {"type":"text","text":"[Developer] PR in review: "},
  {"type":"text","text":"PR #109","marks":[{"type":"link","attrs":{"href":"https://github.com/<owner>/<repository>/pull/109"}}]}
]}]}
```

## Pull requests and Jira

- Jira links a pull request to the issue through the issue key written in the branch name and in the title of the pull request (this needs the GitHub for Jira app). Jira shows it in the "Development" section of the issue.
- Never write `Closes <KEY>` or `Closes #N` in a pull request or a commit: on Jira it closes nothing, and `Closes #N` would close on GitHub an old issue with that number.

## Setup

Used by the setup skill. `<project key>` is the key of the project in Jira, for example `ABC`.

| Need | Command or value |
|------|------------------|
| Statuses in recent use, as candidates for `workflow.status` | `acli jira workitem search --jql "project = <project key> ORDER BY updated DESC" --fields "status" --limit 200 --json`, then the distinct values of `fields.status.name` (verified on 2026-11-26: it returns only the statuses of the issues read) |
| Access to the project | `acli jira project view --key <project key> --json` (verified on 2026-11-26) |
| `tracker.issue.url` | `<site>/browse/{key}`, for example `https://example.atlassian.net/browse/{key}` |
| `tracker.issue.list.ready`, proposed | `acli jira workitem search --jql "project = <project key> AND status = \"<status of ready>\" ORDER BY rank" --fields "key,summary,labels" --json` (verified on 2026-11-26) |
| `tracker.issue.list.started`, proposed | `acli jira workitem search --jql 'project = <project key> AND status in ("<status of in_progress>", "<status of in_review>", "<status of changes_requested>", "<status of human_review>", "<status of ready_to_merge>") ORDER BY rank' --fields "key,summary,status,labels" --json` |
| `tracker.issue.list.human_needed`, proposed | `acli jira workitem search --jql 'project = <project key> AND labels = "{label}" AND statusCategory != Done ORDER BY rank' --fields "key,summary,status,labels" --json` (verified on 2026-12-07: the search sees a label added a few seconds earlier only after a short delay) |
| `tracker.issue.create`, proposed | `acli jira workitem create --project <project key> --type Task --summary "{summary}" --description-file {file} --label "{label}" --json` |
| Risk labels | a label exists in Jira as soon as an issue carries it: nothing to create |
