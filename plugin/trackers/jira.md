# Jira tracker profile

The issues are the work items of a Jira Cloud site. The commands call the script `{plugin}/scripts/jira`, which talks with the REST API of Jira and needs only Python 3.9 or later. It acts with the account of the developer's credentials (see "Credentials"), whichever role runs it. Reads print JSON with the texts already converted to plain text; writes print one line. An error goes to the standard error, with exit code 1 when Jira refused the call and 2 when the credentials or the command are wrong.

Default commands, used when the config file does not set the key. `<jira>` stands for `python3 {plugin}/scripts/jira --site "{config:tracker.site}" --cloud-id "{config:tracker.cloud_id}"`, written out in full in the config file:

| Key | Default |
|-----|---------|
| `tracker.identity` | `<jira> whoami` |
| `tracker.issue.read` | `<jira> issue read {key}`: the key, `summary`, `status`, `labels`, `parent`, `issuelinks` (each with its relation, key and status) and `description` |
| `tracker.issue.transition` | `<jira> issue transition {key} --status "{status}"`: it takes the transition that leads to the status with that name, and when there is none it says which statuses the issue can reach |
| `tracker.issue.add_dependency` | `<jira> issue link --blocker {blocker} --blocked {blocked}` |
| `tracker.issue.list.blocked_by` | `<jira> issue search --jql 'issue in linkedIssues({key}, "is blocked by") AND statusCategory != Done' --fields "summary,status"`: it prints `[]` when the issues that block are all done |
| `tracker.issue_comment.create` | `<jira> comment create {key} --body-file {file}` |
| `tracker.issue_comment.list.all` | `<jira> comment list {key}`: every comment, oldest first, with `author`, `created` and `body` |
| `tracker.issue_label.add` | `<jira> label add {key} --label "{label}"` |
| `tracker.issue_label.replace` | `<jira> label replace {key} --from "{from}" --to "{to}"` |
| `tracker.issue_label.remove` | `<jira> label remove {key} --label "{label}"` |

The other labels of an issue stay as they are when a label is added, replaced or removed.

## Requirements

| Tool | Installed | Authenticated | How to install |
|------|-----------|---------------|----------------|
| `python3`, 3.9 or later | `python3 --version` | not checked here: the account is set up and checked at the end of the configuration, see "Credentials" in "Setup" | https://www.python.org/downloads/ |

## Credentials
Every developer gives the factory a Jira account in `.pianola/local/jira.json`, in the main checkout of the project; the script finds it also from a worktree. The folder `.pianola/local/` is excluded from git. The file holds:

```json
{"email": "<email of the account>", "token": "<API token>", "token_type": "api_token"}
```

- **`token_type`:** `api_token` for the token of a user account, created at https://id.atlassian.com/manage-profile/security/api-tokens; `service_account` for the scoped token of an Atlassian service account, which calls Jira through the gateway and so needs `tracker.cloud_id`.
- **Environment:** `PIANOLA_JIRA_EMAIL`, `PIANOLA_JIRA_TOKEN` and `PIANOLA_JIRA_TOKEN_TYPE`, when set, replace the fields of the file one by one, for example in a pipeline.
- **The token:** only the human writes it in the file. An agent never reads, writes or prints it.

## How comments are written
Comments and descriptions are written in Markdown, which the script converts for Jira: paragraphs, line breaks, bullet and numbered lists, fenced code blocks, `**bold**`, `*italic*`, `` `code` ``, `[text](address)` and bare addresses. Anything else passes as text. The author is written in bold, `**[Developer]** <type>: ...`.

## Pull requests and Jira

- Jira links a pull request to the issue through the issue key written in the branch name and in the title of the pull request (this needs the GitHub for Jira app). Jira shows it in the "Development" section of the issue.
- Never write `Closes <KEY>` or `Closes #N` in a pull request or a commit: on Jira it closes nothing, and `Closes #N` would close on GitHub an old issue with that number.

## Setup

Used by the setup skill. `<project key>` is the key of the project in Jira, for example `ABC`; `<site>` is the site confirmed for `tracker.site`. Before the config file is written, `<jira>` takes the values confirmed for `tracker.site` and `tracker.cloud_id` in place of its `{config:...}` placeholders.

| Need | Command or value |
|------|------------------|
| `tracker.site` | the address of the site, for example `https://example.atlassian.net` |
| `tracker.cloud_id` | `python3 {plugin}/scripts/jira --site "<site>" cloud-id`, which needs no credentials |
| Credentials | create `.pianola/local/jira.json` as in "Credentials", with the email and the token type the human gives and an empty token; then ask the human to write the token in the file, and check it with `tracker.identity`. Show the human the account it prints, and go on only when the human confirms it is the account the factory must act as |
| Statuses of the project, as candidates for `workflow.status` | `<jira> project statuses <project key>`: the statuses of the workflows of the project |
| Access to the project | `<jira> project view <project key>` |
| `tracker.issue.url` | `<site>/browse/{key}` |
| `tracker.issue.list.ready`, proposed | `<jira> issue search --jql 'project = <project key> AND status = "<status of ready>" ORDER BY rank'` |
| `tracker.issue.list.started`, proposed | `<jira> issue search --jql 'project = <project key> AND status in ("<status of in_progress>", "<status of in_review>", "<status of changes_requested>", "<status of human_review>", "<status of ready_to_merge>") ORDER BY rank'` |
| `tracker.issue.list.human_needed`, proposed | `<jira> issue search --jql 'project = <project key> AND labels = "{label}" AND statusCategory != Done ORDER BY rank'` (verified on 2026-12-07: the search sees a label added a few seconds earlier only after a short delay) |
| `tracker.issue.create`, proposed | `<jira> issue create --project <project key> --type Task --summary "{summary}" --description-file {file} --label "{label}"`: it prints the key of the new issue |
| Risk labels | a label exists in Jira as soon as an issue carries it: nothing to create |
