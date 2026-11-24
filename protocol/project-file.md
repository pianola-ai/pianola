# The project file

Every agent starts by reading the project file: `.software-factory/project.md`, at the project root. It holds what changes from project to project.

## Content

- **The YAML header** holds values and commands. They are referred to by key, in the form `section.key`, for example `workspace.create`.
- **The body** holds the project's rules in words, in sections: "All agents" and one for each role. An agent reads "All agents" and the section of its role.

## Missing keys

If a key is not in the project file, its value is the default of its profile:
- `<plugin folder>/trackers/<tracker.kind>.md` for the keys `tracker.*`
- `<plugin folder>/pull_requests/<pull_request.kind>.md` for the keys `pull_request.*`

Read both profiles. If the project file is missing, or a key you need has no value in either place, stop and end your report with "DECISION NEEDED: <what is missing>".

## Placeholders

In the commands and patterns of the project file:

| Placeholder | Meaning |
|-------------|---------|
| `{key}` | the issue reference received by the agent, for example a tracker key |
| `{number}` | the numeric part of the issue reference |
| `{slug}` | a short name for the issue. Only the developer builds it, once, from the issue title and following the rule in `workspace.slug`, and it becomes part of the branch name. Every other role reads it from the branch, following `workspace.branch_pattern`: a role never builds it again from the title |
| `{workspace}` | the folder of the workspace the command is about: the value of its `worktree_dir` key if the project sets it, otherwise the folder where the command that created the workspace put it |
| `{title}` | the title of the pull request |
| `{pr}` | the number of the pull request |
| `{branch}` | the name of the branch of the pull request |
| `{status}` | a tracker status name |
| `{issue_url}` | the value of `tracker.issue_url` with `{key}` filled in |
| `{level}` | a risk level, `high` or `low` |
| `{summary}` | the title of an issue to create |
| `{label}` | the risk label of an issue to create: `risk.label` with `{level}` filled in |
| `{blocker}` | the reference of the issue that blocks another one |
| `{blocked}` | the reference of the issue that is blocked |
| `{file}` | the path of a temporary file |
