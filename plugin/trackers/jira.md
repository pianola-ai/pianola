# Jira tracker profile

Default commands, used when the config file does not set the key:

| Key | Default |
|-----|---------|
| `tracker.read_issue` | `acli jira workitem view {key} --fields "summary,status,labels,parent,issuelinks,description" --json` |
| `tracker.list_comments` | `acli jira workitem comment list --key {key} --json` |
| `tracker.add_comment` | `acli jira workitem comment create --key {key} --body-file {file}` |
| `tracker.transition` | `acli jira workitem transition --key {key} --status "{status}" --yes` |
| `tracker.replace_label` | `acli jira workitem edit --key {key} --remove-labels "{from}" --labels "{to}" --yes` (verified on 2026-11-23 on a test issue: `--labels` adds to the existing labels, it does not replace them) |
| `tracker.add_dependency` | `acli jira workitem link create --out {blocker} --in {blocked} --type Blocks --yes` (verified on 2026-11-23: `--out` is the issue that blocks, `--in` the one that is blocked) |
| `tracker.blocked_by` | issue links of type "is blocked by" that point to an issue not in the Done status |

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
