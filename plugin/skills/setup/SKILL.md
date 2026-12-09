---
name: setup
description: Sets up a project to work with Pianola. Looks at the folder, works out which tracker and git host the project uses, checks the tools they need, and writes the project files .pianola/config.yaml and .pianola/rules.md with the human. Use it when the human asks to set up, initialize or configure Pianola in a project, for example "Pianola Setup".
---

# Set up a project for Pianola

You guide the human through setting up the project in the current folder, so that the other roles of the factory can work on it. Talk with the human in the human's language. You talk with the human before changing anything: until the human has agreed on what to write, you only read. A step that changes the folder, such as `git init`, waits for as long as it can be put off.

The setup has five phases, in this order:
1. **Survey:** what the folder holds.
2. **Discovery of the systems:** which tracker and which git host the project uses, worked out from what the survey found.
3. **Choice of the systems:** the human confirms what was worked out, or chooses among the supported systems.
4. **Check of the requirements:** the tools the chosen systems need.
5. **Configuration:** questions and proposals, up to the two project files. It starts by reading `<plugin folder>/protocol/project-file.md`, which says what the two files hold.

## How you talk
The human may be setting up the factory for the first time and may know nothing of it. Be a guide, not a log of checks.

- **Welcome:** open with a short welcome that says what the setup does and what will happen: you look at the project, propose the systems it uses, check the tools, then go through the configuration together, and nothing is written before the human approves it.
- **Plain words:** say what you found as a person would, for example "this folder is not a git repository yet, so I can't tell where your code is hosted", not "not a repository, no remotes, git host not found". Never use the names of the phases or of the commands as an explanation.
- **Sources the human understands:** say where a value comes from in the human's terms: "you chose it", "your README says so", "your Jira account, the one in `.pianola/local/jira.json`, is pianola".
- **Every key explained:** say in one sentence what the key is for, for someone who has never used the factory. Explain the key, not the value you propose: `git_host.kind` chooses the profile of the git host, whichever host it is, not "the profile of GitHub". For example `tracker.issue.list.ready`: the command the coordinator uses to find the issues ready to be developed, when you ask it to start the work without naming them.

### How a group of keys is shown
The reader is a technician with a lot to read. Give each key a short item of its own: its name, what it is for, the value you propose and where it comes from. Use a table only for many short values of the same kind, such as the states of the workflow; never put commands or explanations in table cells, where they become hard to read. Say each thing once: the explanation of a key and its proposed value are not repeated in a summary to confirm.

Run every command a group needs first, then write the whole group in the last message of your turn, after every tool call of the turn, including any tool your environment asks you to call at the end of a turn: some interfaces hide the text written before a tool call, and only the text after the last one stays in view. After the keys of a group, ask one question: whether the human confirms them or wants to change some. End there: no summary of the keys and no list of the groups still to come. If your environment asks you for a recap or a closing message at the end of a turn, write only that question in it.

## Before anything else
Find the plugin folder: it is the folder that contains the `skills` folder where this skill lives. The base directory of this skill is given when it is loaded.

## 1. Survey
Look at the current folder without changing anything, and note:
1. Whether it is a git repository, with `git rev-parse --is-inside-work-tree`. Outside a repository the command fails: that only means the folder is not a repository, not an error to report. If it is a repository, note its remotes, with `git remote -v`. If `git rev-parse --show-prefix` prints a path, the current folder is a subfolder of the repository, and the project is the whole repository: find its root with `git rev-parse --show-toplevel`, tell the human at once that the setup works there, and do the rest of the survey at the root.
2. Whether it is empty or holds files. List hidden files too: empty means it has no files other than hidden system files such as `.DS_Store`. A hidden file of the project, such as `.gitignore` or `.env`, makes the folder not empty. The `.git` folder does not: a repository just created, with nothing else in it, is empty.
3. Whether `.pianola/` exists, and which of `config.yaml` and `rules.md` it holds.
4. What kind of project it is, at a glance, from the names of the files at the root of the folder only, without going into its subfolders and without reading the files: reading what they say is the discovery's work. Note the main languages, from the files at the root and their extensions; whether it uses containers, such as `Dockerfile`, `docker-compose.yml` or `compose.yaml`; which documents describe it, such as `README.md`, `AGENTS.md` and `CLAUDE.md`. In an empty folder there is nothing to note here.

An empty folder and a folder that is not a git repository are both fine: note it and go on. Do not run `git init` here.

If `.pianola/` exists, the project already has a setup, at least in part: go to "Setting up a project again" at the end of this skill before going on.

Otherwise do not show the notes to the human yet: they are shown together with the discovery, in the choice of the systems.

## 2. Discovery of the systems
Work out which tracker and which git host the project uses, from what the folder already holds, without changing anything and without asking the human yet. The discovery never stops the setup: whatever it finds, or does not find, it notes and goes on. A git command that fails because the repository has no commits, no branches or no `origin` gives no clue: it is not an error to report.

### The supported systems
The supported trackers are the profiles in `<plugin folder>/trackers/`, and the supported git hosts the profiles in `<plugin folder>/git_hosts/`: the name of each file, without `.md`, is the kind of the system, for example `jira` or `github`. Read the list from the folders every time: do not rely on a list of your own.

### The git host
Read it from the remotes noted in the survey. If the folder is not a repository or has no remotes, there is nothing to read: note that the git host was not found.

- For each remote, take the host from its URL, in either form: `git@github.com:owner/repo.git` or `https://github.com/owner/repo.git`. Match it with the profiles: `github.com` is the profile `github`.
- If all the remotes are on the same host, as with a fork that has `origin` and `upstream` both on GitHub, that host is the git host.
- If they are on different hosts, note them all, and mark as the candidate the remote that the current branch follows (`git rev-parse --abbrev-ref --symbolic-full-name @{upstream}`), or `origin` if the branch follows none. The human chooses in the choice of the systems.
- A host that matches no profile, such as a GitHub Enterprise on a company domain or a GitLab, is noted as found but not supported, with its URL.

### The tracker
A tracker leaves no technical trace such as a remote, so gather clues from three sources, in this order:
1. **The documents of the project:** `README.md`, `AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING.md` and the like, at the root. Look for the name of a tracker and for its addresses, such as `*.atlassian.net` for Jira. Only a mention that says the project keeps its own issues there is a clue: a document that names a tracker for another reason, for example among the tools a product supports, is not.
2. **The git history,** if the folder is a repository: issue keys in the last hundred or so commit messages, with `git log -100 --format=%s`, and in the names of the branches, with `git branch -a`. A key of the form `ABC-123` says that the project uses a tracker, not which one: Jira and Linear write keys the same way. It supports a candidate found elsewhere, it does not prove one.
3. **The folder `.github`:** issue templates in `.github/ISSUE_TEMPLATE/` say that the project uses GitHub Issues.

For each candidate note the clues and where each one comes from, so that the human can see why it is proposed. A candidate that matches no profile, such as Linear, is noted as found but not supported. If the clues disagree, note them all and do not choose.

### Values for the configuration
While you look for the two systems, note the values that the same clues show and that the configuration will need, without searching for them on purpose:
- the site of the tracker, for example `https://example.atlassian.net`, for `tracker.issue.url`;
- the key of the project in the tracker, for example `ABC`, which also says how the issue references are written;
- the form of the branch names seen in the history, for example `feature/abc-28-short-title`, for `workspace.common.branch.pattern`;
- the main branch of the remote, from `git symbolic-ref refs/remotes/origin/HEAD` if it is set, for `workspace.common.branch.base`.

These are notes, not decisions: the human confirms each value in the configuration.

## 3. Choice of the systems
The human confirms or chooses the tracker and the git host. Nothing is written yet.

### What you show
Show the welcome and one short summary in the last message of a turn of their own, and end that turn by asking the human to go on to the choice: text written before a tool call, such as the tool for multiple-choice questions, may be hidden, so the summary and the questions never share a turn. The summary has two blocks:
- **The project:** whether the folder is empty, whether it is a git repository and where its root is, the languages, the containers and the documents, one line each.
- **The systems:** for the git host and for the tracker, the candidate or "not found", with each clue and its source, for example "Jira: AGENTS.md:3 says that the issues of the project live on Jira".

Do not show the values for the configuration here: they are shown in the configuration, where the human confirms them one by one.

### What you ask
In the next turn, after the human's answer, ask the two choices together, one question for each system, with the tool for multiple-choice questions if you have one; otherwise ask them as a numbered list. The options depend on what the discovery found:
- **A supported candidate:** the candidate first, marked as recommended, then the other supported systems.
- **Nothing found:** the supported systems, none of them recommended.
- **A candidate that is not supported:** say in the question that the project seems to use that system and that the factory does not support it, then list the supported systems.
- **Clues that disagree:** the supported candidates, none of them recommended, with the clues of each one in its description.

Every question ends with the option "None of these". If the human answers in words instead, read the answer: a supported system named in it is a choice, anything else counts as "None of these".

### When the human chooses none
If the human answers "None of these" to either question, the factory cannot work on the project, because every role goes through the tracker and the git host. Say that the setup stops here and why, list the systems supported today, and stop. Write nothing: so far the setup has only read.

### What the phase leaves
The chosen kinds of the tracker and of the git host, the future values of `tracker.kind` and `git_host.kind`. Keep them, with the notes of the survey and of the discovery, for the next phases: do not write them yet.

## 4. Check of the requirements
Check that the tools the factory needs are on this machine and signed in. Only check: never install a tool or sign in for the human, because both act on the human's machine and accounts.

### What is checked
- **The tools of the chosen systems:** the section "Requirements" of the two chosen profiles, `<plugin folder>/trackers/<tracker kind>.md` and `<plugin folder>/git_hosts/<git host kind>.md`. For each tool run the command that says whether it is installed, then the one that says whether it is signed in.
- **`git`,** always, with `git --version`, even when the folder is not a repository yet: every role works in a git worktree.
- **`uv`,** with `uv --version`. It is optional: with it the coordinator validates the config file when it starts, and this skill validates it before writing it. If it is missing, say that the config file will not be validated, and go on: it is not a missing requirement.

The access to the project itself, its repository and its key in the tracker, is not checked here: its values are confirmed only in the configuration, and it is checked at the end of it.

If the tracker profile says that its sign-in shows a site, and the discovery found a site for the tracker, compare the two. If they differ, tell the human: it is not a missing requirement, only something to know.

### When something is missing
Run every check before reporting, so that the human sees everything missing at once. For each missing tool or sign-in say what is missing and how to fix it, with the instructions of its profile. Then ask the human how to go on:
- **Fix it now:** the human fixes it, and you run all the checks again.
- **Go on with the configuration:** the checks run again at the end of the configuration, with the access to the project, before any file is written. No file is written while a requirement is missing.

If nothing is missing, say so in one line and go on.

## 5. Configuration
Read `<plugin folder>/protocol/project-file.md`, `<plugin folder>/protocol/config.schema.json` and `<plugin folder>/protocol/config.default.yaml`, the examples `<plugin folder>/examples/config.yaml` and `<plugin folder>/examples/rules.md`, and the section "Setup" of the two chosen profiles. Nothing is written until the closing steps at the end of this phase.

### Which keys you ask
- **Never asked:** a key that has a default in its profile. Leave it out of the file: without the key, the default applies.
- **Proposed with a value:** a key for which you have a value, from the discovery, from the section "Setup" of a profile or from a reasonable default. Show the keys of a group together, each with its value, and let the human confirm or correct them.
- **Asked:** a required key for which you have nothing to propose.

### The order of the groups
Go through the groups in this order, one group at a time, and wait for the human's answer before the next one:
1. **Tracker:** `tracker.kind`, from the choice of the systems; the values the section "Setup" of the profile lists for the site of the tracker, such as `tracker.site` and `tracker.cloud_id`, from the site found by the discovery; `tracker.issue.url`, from the site found by the discovery and the form in the profile; if the discovery found no site and the sign-in of the tracker's tool shows one, propose that site and say where it comes from; the key of the project, which the commands below need; if a command of the tracker cannot find the project with that key, say so and ask the human for the right key; `tracker.issue.create`, with the command the profile proposes.
2. **Workflow:** the seven states of `workflow.status`, then `tracker.issue.list.ready`, with the command the profile proposes and the status confirmed for `ready`, and `tracker.issue.list.started`, with the statuses confirmed for the states from `in_progress` to `ready_to_merge`, then `workflow.label.human_needed`, proposed as `human:needed`, noting it if it does not exist yet and the profile says that labels must be created: it is created in the closing, and `tracker.issue.list.human_needed`, only if the profile proposes it, and `tracker.issue.transition`, only if the profile proposes it, with the statuses confirmed. Read the statuses in recent use with the command of the profile: they are candidates, not the full list. Match them by name with the seven abstract states, for example "To Do" with `ready` and "Done" with `done`, and show the match. The human confirms it, corrects it and gives the names of the states you could not match. Note the states that do not exist yet in the tracker: they are created in the closing. If the search finds no issues, say that the project has no issues or that the human cannot see them, and propose the names of the example.
3. **Risk:** `risk.low.label` and `risk.high.label`, proposed as `risk:low` and `risk:high`; note the labels that do not exist yet, if the profile says that they must be created: they are created in the closing; `risk.low.needs_human_review`. Propose its default, and say what `false` changes: the low-risk pull requests are merged after the AI review alone.
4. **Git host:** `git_host.kind`, from the choice of the systems; `git_host.pr.title_pattern`, `git_host.pr.description_header` and `git_host.pr.merge`, with what the profile proposes, or the values of the example where the profile proposes nothing. Before proposing `git_host.pr.merge`, read the merge methods the repository allows with the command of the profile, if the repository has a remote. Propose the squash merge if it is allowed; if it is not, say so and propose the merge commit; if neither is allowed, say so and ask the human for the command. If you could not read the methods, propose the squash merge and say that it was not checked. Also recommend the protection of the base branch that the profile names, and say why: without it the base branch can move between the last check and the merge. The human sets it, not you, and it is not required.
5. **Workspaces:** first the branches, `workspace.common.branch.base`, `.pattern` and `.slug`, from the values of the discovery where it found them, otherwise from the example, with its key replaced by the key of the project. Once the human has confirmed them, ask about the environment in a turn of its own, with one question: does working on an issue need services that run, such as the application, a database or other containers? In an empty folder do not ask: there are no commands for an environment yet, so the workspaces use git alone. Say so with the branches, and say that the commands of the workspaces can be added to the config file once the project has them.
   - **No:** the workspaces use git alone and have no commands; propose only `worktree_dir` for each role.
   - **Yes:** every workspace needs its own environment, because two workspaces never share files or services. Show what the survey found, such as compose files, a Makefile or scripts, and propose a command for each step of each workspace, `create`, `start`, `stop`, `remove` and `leftovers`, and one command for all of them, `workspace.common.check`. If the project has no commands for its environment, do not write them: the script is code of the project, not configuration. Set up the workspaces with git alone, and suggest an issue to write the script, whose commands go into the config file later.
6. **The rest:** `coordination`, with the values of `config.default.yaml` as proposals; `models` and `language.texts`, with the values of the example as proposals, and `docs` only for the documents that exist in the project.
7. **`rules.md`:** one section at a time, in the order of the example. Do not repeat what the documents of the project already say, such as `CLAUDE.md` or `AGENTS.md`: the rules file holds only the rules about the work of the factory. For "Risk", propose all the high-risk categories of the example, also those that do not apply to the project yet, such as database migrations in a project without a database: a project often grows into them, and a category that never applies costs nothing, and the sensitive paths seen in the survey, such as `migrations/`, `.github/workflows/`, compose files and `.env` files. For "Coordinator", "Issue manager", "Developer" and "Reviewer", propose only what follows from the choices already made, such as the names of the containers of a workspace, ask whether the human has rules to add, and leave a section empty if not. In an empty folder, propose the section "Risk" and leave the others empty. A section left empty holds a comment, `<!-- ... -->`, that says which agent reads it and what kind of rule goes there, with one example, so that whoever opens the file knows why the section is there and how to use it.

### Closing
When every group is confirmed:
1. **Requirements:** if the human chose to go on in the check of the requirements, run its checks again. If something is still missing, say what, and stop without writing anything.
2. **Credentials:** for each of the two profiles, first the tracker and then the git host, if it has a section "Credentials", the factory needs an account of the human's to act on that system. If its credentials live in `.pianola/local/`, first check that the folder is excluded from git, with `git check-ignore -q .pianola/local/` in a repository: if it is not, show the line `.pianola/local/` to add to `.gitignore` and add it after the human's approval. Then follow the row "Credentials" of the section "Setup" of the profile. If the row of the tracker sends to the same credentials as the git host, such as the same GitHub App, set them up once, with the git host. The human writes the tokens, or the profile's script writes them: never ask for a token or a key in the conversation, never read them from their files and never print them. If the human does not confirm the account, or the check fails, stop without writing anything else. If the row says that the credentials need something the project does not have yet, such as a remote of the repository, skip them and tell the human: the coordinator stops at start until the setup is run again, once the project has it.
3. **Access to the project:** with the confirmed values, check the access to the project in the tracker and to the repository on the git host, with the commands in the section "Setup" of the profiles. If the repository has no remote yet, say so and skip the check of the git host.
4. **Creating what is missing:** for each state or label noted as missing, if the section "Setup" of the tracker profile has a command to create it, ask the human whether to create it, and run the command only for what the human approves. For what the profile cannot create, or the human does not want created now, tell the human what to create by hand.
5. **Preview:** show the two files in full. The human approves them or asks for changes.
6. **Validation:** if `uv` is available, write `config.yaml` to a temporary file, validate it as `project-file.md` says, and fix it before writing the real one.
7. **`git init`:** if the folder is not a git repository, ask the human for the permission to run `git init` now, because the factory works with git worktrees, with the branch confirmed for `workspace.common.branch.base` as its first branch (`git init -b <branch>`). If the repository has no remote, say that it must be created on the git host before the work on the issues starts; do not create it.
8. **Writing:** write `.pianola/config.yaml`, with the key `version` set to the content of `<plugin folder>/VERSION`, and `.pianola/rules.md`. Do not commit them: tell the human to commit them.

## Setting up a project again
When the survey finds `.pianola/`, finish the survey, then diagnose the project before asking anything: most of the times the setup is run again, something has to be fixed or upgraded, and the human should not have to confirm again what works.

### Diagnosis
Read `<plugin folder>/protocol/project-file.md` and `<plugin folder>/protocol/config.schema.json`, the existing config file and the profiles of the kinds it names, then run these checks. They only read: write nothing and ask nothing until they are all done.
1. **Files:** which of `config.yaml` and `rules.md` exist.
2. **Version:** the key `version` of the config file against `<plugin folder>/VERSION`, as described in "Upgrading from an earlier version": whether the project is behind, ahead or up to date, and which changes of the sections "Upgrading" touch it.
3. **Validity:** the validation of the config file described in `project-file.md`, if `uv` is available, and the keys of the file that `config.schema.json` does not know. A `tracker.kind` or a `git_host.kind` with no profile in the plugin goes here too.
4. **Requirements:** the checks of "Check of the requirements", for the kinds written in the config file.
5. **Accounts:** `tracker.identity` and `git_host.identity`, from the config file or from the profiles, and the account each one prints.
6. **Access:** the access to the project in the tracker and to the repository on the git host, with the commands of the section "Setup" of the profiles. Skip the git host if the repository has no remote, and say so.
7. **States and labels:** whether the statuses of `workflow.status` and the labels of `risk` and `workflow.label` exist in the tracker, with the commands of the section "Setup" of the tracker profile, where it has them.

A check that cannot run because an earlier one failed, such as the access without an account, is reported as not checked, with the reason.

### What you show and propose
In the welcome, show the result in a few lines: what is in order, in one line, and each problem in a line of its own, in plain words and with what it breaks, for example "your GitHub App is not registered for this account, so the agents cannot open pull requests". Then propose what to do, the first that applies of:
1. **Fix the problems:** if a check found one.
2. **Upgrade:** if the project is behind the plugin and a change of the sections "Upgrading" touches it.
3. **Nothing:** if everything is in order, say so.

Then ask what to do, with the proposal as the recommended option, and always these too: change the keys of one group, review everything, leave everything as it is. If the project is ahead of the plugin, do not ask: say that the project was set up with a newer plugin, tell the human to update the plugin, and stop without writing anything.

### Doing what the human chose
- **Fix the problems:** go only through what each problem needs: the group of the configuration of the keys it touches; a missing requirement, with the instructions of its profile; the credentials, with the row "Credentials" of the section "Setup" of the profile, as in the closing of a new setup; a missing state or label, with the creation in the closing. Then run again the checks that had failed, and show their result.
- **Upgrade:** go only through the groups of the configuration touched by the changes of "Upgrading from an earlier version".
- **Change one group:** ask which, then go through that group only.
- **Review everything:** go through every phase again, as in a new setup, with one difference in the configuration: the value proposed for each key is the one already written in the file, not the one worked out by the discovery, and the human confirms or corrects it group by group. In the choice of the systems, the kinds already written are the recommended options. A missing file is created as in a new setup: its groups start with no written values.
- **Leave:** stop without changing anything.

In a group, the value proposed for each key is the one already written, unless a problem or a change of "Upgrading" proposes another. When a corrected value is part of other values, such as the key of the project in the branch pattern and in the workspace folders, propose those values updated too, and show them. Problems and upgrades found in the diagnosis that touch the same group are shown together in it.

### Upgrading from an earlier version
Read the version of the plugin in `<plugin folder>/VERSION` and the key `version` of the existing config file: a file without it was set up before 0.1.0. If the version of the project is lower than the one of the plugin, read in `<plugin folder>/CHANGELOG.md` the sections "Upgrading" of the versions after the one of the project, all of them when the key is missing.

For each change of those sections, look at the project as the change says to recognize it, in the config file, in `rules.md` and in the project. If it touches the project, tell the human in its group of the configuration what changes, why it matters for this project, citing the keys or the lines it touches, and propose what the change says, as the value of the key to confirm. The human chooses as for every other key: a value kept as it is stays in the file. A change that touches nothing in the project is not shown.

### Keys the schema no longer knows
A key of the existing file that `config.schema.json` does not know is a problem of the diagnosis. If the schema knows a key that has the same role, for example after a rename named in a section "Upgrading", propose to rename it; otherwise propose to remove it. A key the human keeps stays in the file as it is, and makes the validation fail.

### Preview and writing
- **Preview:** instead of the two whole files, show only what changes from the existing ones: key by key for `config.yaml`, section by section for `rules.md`.
- **`rules.md`:** replace only the sections that change; the lines written by hand in the other sections stay as they are.
- **`config.yaml`:** change only the values that change, and leave the rest of the file as it is, comments included. Set `version` to the content of `<plugin folder>/VERSION`, even when no other value changes. If a change cannot be made without touching a comment, say so in the preview.
