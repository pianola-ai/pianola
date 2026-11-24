# GitHub pull request profile

Default commands, used when the project file does not set the key:

| Key | Default |
|-----|---------|
| `pull_request.create` | `gh pr create --title "{title}" --body-file {file}` |
| `pull_request.add_comment` | `gh pr comment {pr} --body-file {file}` |
| `pull_request.read` | `gh pr view {pr} --comments` |
| `pull_request.diff` | `gh pr diff {pr}` |
| `pull_request.checks` | `gh pr checks {pr}` |
| `pull_request.files` | `gh pr diff {pr} --name-only` |

Comments and descriptions of a pull request render markdown: the author of a comment is written in bold, `**[Developer]** <type>: ...`.
