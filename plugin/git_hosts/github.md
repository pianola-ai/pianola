# GitHub git host profile

The factory acts on GitHub as a GitHub App of the developer, registered on the account that owns the repository (see "Credentials"). The commands call the script `{plugin}/scripts/github`, which runs `gh` and `git` with the token of the App: pull requests, comments and merges are made by its bot, `<slug>[bot]`, and so are the commits and the pushes of the roles. The script needs Python 3.9 or later and `openssl`, which signs the requests of the App. Its own errors go to the standard error, with exit code 1 when GitHub refused the call and 2 when the App is not set up; `gh` and `git` exit with their own code.

Default commands, used when the config file does not set the key. `<github>` stands for `python3 {plugin}/scripts/github`, written out in full in the config file:

| Key | Default |
|-----|---------|
| `git_host.identity` | `<github> identity`: it prints the bot, and fails when the App is not set up or cannot see the repository of `origin` |
| `git_host.git` | `<github> git` |
| `git_host.pr.create` | `<github> gh pr create --title "{title}" --body-file {file}` |
| `git_host.pr.update` | `<github> gh pr edit {pr} --title "{title}" --body-file {file}` |
| `git_host.pr.read` | `<github> gh pr view {pr}` (verified on 2026-11-27: it prints the pull request and its state, without the comments) |
| `git_host.pr.diff` | `<github> gh pr diff {pr}` |
| `git_host.pr.checks` | `<github> gh pr checks {pr}` (its exit codes are the ones the schema asks for; without checks it exits with 1) |
| `git_host.pr.checks_count` | `<github> gh pr view {pr} --json statusCheckRollup --jq ".statusCheckRollup \| length"` (without the backslash, which only escapes the table; verified on 2026-12-02: it prints 0 without checks) |
| `git_host.pr.files` | `<github> gh pr diff {pr} --name-only` |
| `git_host.commit.checks` | `<github> gh run list --commit {commit}` (it lists the GitHub Actions runs only) |
| `git_host.pr_comment.create` | `<github> gh pr comment {pr} --body-file {file}` |
| `git_host.pr_comment.list.all` | `<github> gh pr view {pr} --comments` (verified on 2026-11-27: it prints only the comments, without the title and the description of the pull request) |

Comments and descriptions of a pull request render markdown: the author of a comment is written in bold, `**[Developer]** <type>: ...`.

## Requirements

| Tool | Installed | Authenticated | How to install |
|------|-----------|---------------|----------------|
| `gh`, the GitHub command line | `gh --version` | not needed: it acts with the token of the App | https://cli.github.com/ |
| `python3`, 3.9 or later | `python3 --version` | not checked here: the App is set up and checked at the end of the configuration, see "Credentials" in "Setup" | https://www.python.org/downloads/ |
| `openssl` | `openssl version` | not needed | it comes with macOS and most Linux systems; on Windows, with Git for Windows |

## Credentials
Every developer gives the factory a GitHub App, registered on the account that owns the repository, a user or an organization. The App belongs to the account, not to a project: every project of the account uses the same App and the same installation, and a new project only adds its repository to the installation. Its files are in `~/.config/pianola/github/<account>/`, outside every repository (`$XDG_CONFIG_HOME/pianola/` when that variable is set):

- **`github-app.pem`:** the private key of the App, readable only by the developer. The script passes it to `openssl` and nothing else reads it.
- **`github.json`:** `client_id`, `slug`, `app_id`, `installation_id` and `bot_id`. None of them is a secret.
- **`token.json`:** the token of the installation, which lasts one hour, with its expiry. The script asks for a new one five minutes before it expires.

The account of a project is the owner of its remote `origin`. For `git`, the script turns a remote of github.com into HTTPS for that one command, so that a push never goes through the developer's SSH key, and gives git the token and the bot as author and committer; it changes neither the configuration of the repository nor the developer's. An agent never reads, writes or prints the key or the token.

## Setup

Used by the setup skill. `<github>` is written out in full, as in the defaults.

| Need | Command or value |
|------|------------------|
| Credentials | they need the remote `origin` on github.com, whose owner is the account of the App: if the repository has none yet, skip them. Run `<github> register` in the repository, in the background, because it waits for the human: if the account of `origin` has no App yet, it prints an address on localhost, then waits until GitHub sends back the key, which it writes without printing it. Read the address from its output and ask the human to open it, to check the name of the App and to create it; the command ends when the App is registered. Before that, tell the human the permissions the App will ask for, because GitHub shows them only at the installation: actions, checks and statuses to read; contents, issues and pull requests to read and write. Then it prints the address where the human installs the App, or adds the repository to an installation that exists already: ask the human to do it, and to choose the repositories of the project. When the human says it is done, run `<github> installation`, then check with `git_host.identity`. Show the human the bot it prints, and go on only when the human confirms it |
| Access to the repository | `<github> gh repo view --json nameWithOwner`, run in the repository |
| Merge methods the repository allows | `<github> gh repo view --json squashMergeAllowed,mergeCommitAllowed,rebaseMergeAllowed`, run in the repository |
| Protection to recommend for the base branch | the rule "Require branches to be up to date before merging", or a merge queue: the human sets it in the repository |
| `git_host.pr.merge`, proposed | `<github> gh pr merge {pr} --squash` |
| `git_host.pr.merge`, proposed when the repository does not allow squash merges | `<github> gh pr merge {pr} --merge` |
