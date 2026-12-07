# The project files

Every agent starts by reading the two project files, in the folder `.pianola/` at the project root. They hold what changes from project to project.

## Content

- **The config file**, `.pianola/config.yaml`, holds values and commands. They are referred to by key, in the form `section.key`, for example `tracker.issue_comment.create`: in the file, `tracker` is a mapping and `add_comment` one of its keys. A key can sit deeper, for example `workspace.build.create`, where `build` is a mapping inside `workspace`. Every key, with its meaning, is described in `<plugin folder>/protocol/config.schema.json`.
- **The rules file**, `.pianola/rules.md`, holds the project's rules in words, in sections: "All agents", one for each role ("Coordinator", "Issue manager", "Developer", "Reviewer") and "Risk". An agent reads "All agents" and the section of its role; the coordinator, the issue manager and the reviewer also read "Risk". A section that is missing counts as empty.

An example of each file, with every key of the schema, is in `<plugin folder>/examples/config.yaml` and `<plugin folder>/examples/rules.md`.

A value of the config file is a value or a command, never a rule in words. A command that checks something, such as `workspace.common.check`, passes when it exits with 0 and fails otherwise.

## Missing keys

If a key `tracker.*` or `git_host.*` is not in the config file, its value is the default of its profile:
- `<plugin folder>/trackers/<tracker.kind>.md` for the keys `tracker.*`
- `<plugin folder>/git_hosts/<git_host.kind>.md` for the keys `git_host.*`

For every other key, its value is the one in `<plugin folder>/protocol/config.default.yaml`, if it has one.

Read both profiles and that file. The values of the examples are never defaults. If one of the two project files is missing, or a key you need has no value in any of these places, stop and end your report with "DECISION NEEDED: <what is missing>".

## Validation

The config file can be validated against the schema with `uv run <plugin folder>/scripts/validate-config.py .pianola/config.yaml`. It needs `uv`; without it, the config file is not validated. The coordinator runs it when it starts.

## Placeholders

In the commands and patterns of the config file:

| Placeholder | Meaning |
|-------------|---------|
| `{key}` | the issue reference received by the agent, for example a tracker key |
| `{number}` | the numeric part of the issue reference |
| `{slug}` | a short name for the issue. Only the developer builds it, once, from the issue title and following the rule in `workspace.common.branch.slug`, and it becomes part of the branch name. Every other role reads it from the branch, following `workspace.common.branch.pattern`: a role never builds it again from the title |
| `{workspace}` | the folder of the workspace the command is about: the value of its `worktree_dir` key if the project sets it, otherwise the folder where the command that created the workspace put it |
| `{title}` | the title of the pull request |
| `{pr}` | the number of the pull request |
| `{commit}` | the hash of a commit |
| `{branch}` | the name of the branch of the pull request |
| `{status}` | a tracker status name |
| `{issue_url}` | the value of `tracker.issue.url` with `{key}` filled in |
| `{summary}` | the title of an issue to create |
| `{label}` | a label of the config file: the risk label of an issue to create, or to add to an issue that has none (`risk.low.label` or `risk.high.label`), or the label of `workflow.label` that the command puts, removes or looks for |
| `{from}` | the label to take away from an issue |
| `{to}` | the label to put on an issue in place of `{from}` |
| `{blocker}` | the reference of the issue that blocks another one |
| `{blocked}` | the reference of the issue that is blocked |
| `{file}` | the path of a temporary file |
| `{plugin}` | the plugin folder, the folder that holds `protocol/` and `trackers/`, so that a command can run a script of the plugin |
| `{config:<key>}` | the value of the key `<key>` of the config file, for example `{config:tracker.site}`; an empty string when the key has no value in the config file, in its profile or in `config.default.yaml` |
