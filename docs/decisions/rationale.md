# Rationale
The current rationale of the project's design: the rules in force and why. The history of each rule is in the ADRs linked from its point. See the [constitution](README.md) for how the register works.

## Index

| Question                                                        | Point                                                                                    |
| --------------------------------------------------------------- | ---------------------------------------------------------------------------------------- |
| Who does what in the factory?                                   | [A-1](#a-1-an-issue-manager-follows-each-issue)                                          |
| Why is the coordinator a skill and not an agent?                | [A-2](#a-2-the-coordinator-runs-in-the-humans-session)                                   |
| What is the protocol?                                           | [A-3](#a-3-the-protocol-holds-the-rules-shared-by-all-roles)                             |
| Who answers what an issue leaves open?                          | [A-4](#a-4-the-issue-manager-fills-the-gaps-of-an-issue-only-with-a-cited-source)        |
| When do the rounds of review stop?                              | [A-5](#a-5-the-issue-manager-decides-when-the-rounds-of-review-stop)                     |
| Can the human talk with an issue manager?                       | [A-6](#a-6-the-issue-manager-may-talk-with-the-human-about-its-issue)                    |
| Which account do the roles act as on the tracker?                | [A-7](#a-7-the-roles-act-on-the-tracker-with-the-account-configured-for-the-factory) |
| Which account do the roles act as on the git host?               | [A-9](#a-9-the-roles-act-on-the-git-host-with-the-account-configured-for-the-factory) |
| How is a project configured?                                    | [B-1](#b-1-the-project-configuration-is-a-config-file-and-a-rules-file)                  |
| Where does a missing key of `tracker` or `git_host` come from?  | [B-2](#b-2-profiles-give-the-defaults-of-each-tracker-and-git-host)                      |
| How is a project set up the first time?                         | [B-3](#b-3-a-setup-skill-configures-a-project-with-the-human)                            |
| Where is the default of a key that belongs to no profile?       | [B-4](#b-4-a-default-file-gives-the-values-of-the-other-missing-keys)                    |
| Where are the credentials of the tracker?                       | [B-5](#b-5-the-credentials-of-the-tracker-are-local-to-each-developer) |
| Where are the credentials of the git host?                      | [B-7](#b-7-the-credentials-of-the-git-host-belong-to-the-developers-account-on-the-git-host) |
| How does a project follow a new version of the plugin?          | [B-8](#b-8-the-plugin-has-a-version-and-the-setup-upgrades-the-projects-set-up-with-an-earlier-one) |
| Which states can an issue be in, and who sets them?             | [C-1](#c-1-the-role-that-finishes-a-step-of-the-work-moves-the-issue)                    |
| Where does the state of the work live?                          | [C-2](#c-2-the-tracker-and-the-pull-requests-hold-the-state-of-the-work)                 |
| When is an issue blocked?                                       | [C-3](#c-3-a-tracker-command-lists-the-issues-that-block-an-issue)                       |
| Which issues wait for the human?                                | [C-4](#c-4-a-label-shows-the-issues-that-wait-for-the-human)                             |
| How do the roles talk to each other?                            | [D-1](#d-1-roles-communicate-through-typed-comments-and-short-reports)                   |
| How do the words of the human reach the agents?                 | [D-3](#d-3-the-words-of-the-human-reach-the-agents-as-comments-of-the-issue)             |
| Which pull requests does the human review?                      | [E-1](#e-1-the-reviewer-decides-whether-a-pull-request-passes-through-the-human)         |
| What may the agents not do alone?                               | [E-2](#e-2-agents-act-only-within-what-the-human-has-approved)                           |
| Who raises the risk of a pull request?                          | [E-3](#e-3-the-reviewer-checks-the-sensitive-paths-and-raises-the-risk)                  |
| Who assigns the risk to an issue without one?                   | [E-4](#e-4-the-issue-manager-assigns-the-risk-to-an-issue-without-one)                   |
| What is a workspace?                                            | [F-1](#f-1-a-workspace-is-an-isolated-place-where-one-role-works-on-one-issue)           |
| When are workspaces created and removed?                        | [F-2](#f-2-how-each-role-uses-its-workspace)                                             |
| When is an environment healthy?                                 | [F-3](#f-3-a-command-defines-when-an-environment-is-healthy)                             |
| What happens when the work cannot start?                        | [F-4](#f-4-an-environment-problem-leaves-the-issue-ready-and-opens-a-new-issue-in-ready) |
| How is a branch brought up to date with the base branch?        | [G-1](#g-1-a-branch-is-brought-up-to-date-by-merging-the-base-branch)                    |
| How does a pull request enter the base branch?                  | [G-2](#g-2-a-pull-request-is-merged-as-a-single-commit)                                  |
| In which order are pull requests merged, and when is one ready? | [G-3](#g-3-a-pull-request-is-merged-in-its-turn-up-to-date-and-verified)                 |

## A. Roles and orchestration

### A-1. An issue manager follows each issue
The work is split between the human and four agent roles, each in its own context: the coordinator follows the project, and an issue manager for each issue launches the developer and the reviewer and follows the issue until it waits for something else. The three roles below the coordinator are agent types of the plugin, launched as subagents with a short assignment; neither the coordinator nor the issue manager writes or reviews code. → [ADR-PIA-001](ADR/ADR-PIA-001%20-%20The%20roles%20of%20the%20factory.md), [ADR-PIA-003](ADR/ADR-PIA-003%20-%20Developer%20and%20reviewer%20are%20subagents%20defined%20by%20the%20plugin.md), [ADR-PIA-027](ADR/ADR-PIA-027%20-%20An%20issue%20manager%20follows%20each%20issue.md), [ADR-PIA-037](ADR/ADR-PIA-037%20-%20The%20issue%20manager%20may%20talk%20with%20the%20human%20about%20its%20issue.md)

### A-2. The coordinator runs in the human's session
The coordinator is a skill loaded in the human's own session, because it talks to the human and is woken up by the agents it launches. → [ADR-PIA-002](ADR/ADR-PIA-002%20-%20The%20coordinator%20runs%20in%20the%20human%27s%20session.md)

### A-3. The protocol holds the rules shared by all roles
A rule that more than one role must apply in the same way belongs to the protocol, in `protocol/`; role definitions hold only each role's own procedure. → [ADR-PIA-006](ADR/ADR-PIA-006%20-%20The%20protocol%20holds%20the%20rules%20shared%20by%20all%20roles.md)

### A-4. The issue manager fills the gaps of an issue only with a cited source
The issue manager completes an issue only with an answer it derives from a source it cites, in a `Clarification:`; without a source the answer is a new choice, and it asks the human with a `Question:`. → [ADR-PIA-034](ADR/ADR-PIA-034%20-%20The%20issue%20manager%20fills%20the%20gaps%20of%20an%20issue%20only%20with%20a%20cited%20source.md)

### A-5. The issue manager decides when the rounds of review stop
The issue manager judges the rounds of fixes before each new one, and stops with a `Question:` when they reach the limit or do not converge. → [ADR-PIA-035](ADR/ADR-PIA-035%20-%20The%20issue%20manager%20decides%20when%20the%20rounds%20of%20review%20stop.md)

### A-6. The issue manager may talk with the human about its issue
The issue manager may talk with the human about its issue when it runs where the human can reach it; clarifications stay in the conversation, and a decision of the human goes in a `Human answer:` comment before the issue manager acts on it. → [ADR-PIA-037](ADR/ADR-PIA-037%20-%20The%20issue%20manager%20may%20talk%20with%20the%20human%20about%20its%20issue.md)

### A-7. The roles act on the tracker with the account configured for the factory
Every role, the coordinator included, acts on the tracker with the account of the local credentials, so that the tracker tells the factory's changes from the human's; on GitHub Issues the account is the GitHub App of the git host, as in [A-9](#a-9-the-roles-act-on-the-git-host-with-the-account-configured-for-the-factory). → [ADR-PIA-043](ADR/ADR-PIA-043%20-%20The%20roles%20act%20on%20the%20tracker%20with%20the%20account%20configured%20for%20the%20factory.md), [ADR-PIA-050](ADR/ADR-PIA-050%20-%20The%20roles%20act%20on%20GitHub%20Issues%20as%20the%20GitHub%20App%20of%20the%20git%20host.md)

### A-8. The coordinator checks the account of the tracker when it starts
When it starts, the coordinator runs `tracker.identity` and `git_host.identity`, tells the human which accounts the roles act as, and stops before launching anything if a command fails. → [ADR-PIA-045](ADR/ADR-PIA-045%20-%20The%20coordinator%20checks%20the%20account%20of%20the%20tracker%20when%20it%20starts.md), [ADR-PIA-046](ADR/ADR-PIA-046%20-%20The%20roles%20act%20on%20the%20git%20host%20with%20the%20account%20configured%20for%20the%20factory.md)

### A-9. The roles act on the git host with the account configured for the factory
Every role acts on the git host with the account of the factory's credentials, commits and pushes included through `git_host.git`, and the reviewer checks the authors of the commits; on GitHub that account is a GitHub App of the developer, registered with the manifest flow. → [ADR-PIA-046](ADR/ADR-PIA-046%20-%20The%20roles%20act%20on%20the%20git%20host%20with%20the%20account%20configured%20for%20the%20factory.md)

## B. Project configuration

### B-1. The project configuration is a config file and a rules file
The role definitions do not depend on any project: what changes from project to project is in `.pianola/config.yaml`, values and commands described by a schema, and `.pianola/rules.md`, rules in words by role. → [ADR-PIA-004](ADR/ADR-PIA-004%20-%20One%20project%20file%20holds%20everything%20that%20changes%20between%20projects.md), [ADR-PIA-016](ADR/ADR-PIA-016%20-%20The%20project%20configuration%20is%20a%20config%20file%20and%20a%20rules%20file.md)

### B-2. Profiles give the defaults of each tracker and git host
Each supported tracker and git host has a profile with its default commands and writing rules; a key of `tracker` or `git_host` that the config file does not set takes the default of its profile. → [ADR-PIA-005](ADR/ADR-PIA-005%20-%20Profiles%20give%20the%20defaults%20of%20each%20tracker%20and%20pull%20request%20host.md)

### B-3. A setup skill configures a project with the human
The `setup` skill writes a project's two files with the human: it works out the tracker and the git host, checks their tools, goes through the configuration, and writes only what the human approves; on the tracker and the git host it creates what is missing, each object after the human's approval, with the commands of the profile. Run again on a project already set up, it starts from a diagnosis of the project and goes only through what needs fixing or upgrading, unless the human asks for more. → [ADR-PIA-022](ADR/ADR-PIA-022%20-%20A%20setup%20skill%20configures%20a%20project%20with%20the%20human.md), [ADR-PIA-038](ADR/ADR-PIA-038%20-%20The%20setup%20skill%20creates%20on%20the%20tracker%20and%20the%20git%20host%20what%20the%20human%20approves.md), [ADR-PIA-049](ADR/ADR-PIA-049%20-%20The%20setup%20run%20again%20starts%20from%20a%20diagnosis%20of%20the%20project.md)

### B-4. A default file gives the values of the other missing keys
The defaults of the keys that belong to no profile are in `protocol/config.default.yaml`, which every role reads; the role definitions, the protocol and the schema hold no default values. → [ADR-PIA-036](ADR/ADR-PIA-036%20-%20A%20default%20file%20gives%20the%20values%20of%20the%20other%20missing%20keys.md)

### B-5. The credentials of the tracker are local to each developer
The credentials of the tracker live in `.pianola/local/` of the main checkout, excluded from git, and environment variables can replace them; what belongs to the project, such as the site of the tracker, stays in the config file. On GitHub Issues the tracker has no credentials of its own and uses those of the git host, as in [B-7](#b-7-the-credentials-of-the-git-host-belong-to-the-developers-account-on-the-git-host). → [ADR-PIA-042](ADR/ADR-PIA-042%20-%20The%20credentials%20of%20the%20tracker%20are%20local%20to%20each%20developer.md), [ADR-PIA-050](ADR/ADR-PIA-050%20-%20The%20roles%20act%20on%20GitHub%20Issues%20as%20the%20GitHub%20App%20of%20the%20git%20host.md)

### B-6. Commands reach the plugin folder and the values of the config file
The placeholders `{plugin}` and `{config:<key>}` let a command run a script of the plugin and pass it values of the config file. → [ADR-PIA-044](ADR/ADR-PIA-044%20-%20Commands%20reach%20the%20plugin%20folder%20and%20the%20values%20of%20the%20config%20file.md)

### B-7. The credentials of the git host belong to the developer's account on the git host
The credentials of the git host live in a folder of the developer for each account of the git host, outside every repository, shared by the projects of that account; the account of a project is the owner of its remote `origin`. → [ADR-PIA-047](ADR/ADR-PIA-047%20-%20The%20credentials%20of%20the%20git%20host%20belong%20to%20the%20developer%27s%20account%20on%20the%20git%20host.md)

### B-8. The plugin has a version and the setup upgrades the projects set up with an earlier one
`plugin/VERSION` holds the version of the plugin and the key `version` of the config file the one a project was set up with; the setup upgrades a project with the sections "Upgrading" of `plugin/CHANGELOG.md`, and the coordinator stops when the two versions are not compatible. → [ADR-PIA-048](ADR/ADR-PIA-048%20-%20The%20plugin%20has%20a%20version%20and%20the%20setup%20upgrades%20the%20projects%20set%20up%20with%20an%20earlier%20one.md)

## C. State of the work

### C-1. The role that finishes a step of the work moves the issue
The roles work with seven abstract issue states, mapped by each project to its tracker's statuses, and an issue is moved by the role that finishes a step of the work: the developer when it starts, when it delivers and when it has resolved conflicts in a pull request ready to merge; the reviewer after the review; the human after its test, or to test a pull request before its merge; the issue manager after the merge; the coordinator only for the issue that fixes an environment problem. → [ADR-PIA-007](ADR/ADR-PIA-007%20-%20Abstract%20issue%20states%20mapped%20to%20the%20tracker.md), [ADR-PIA-018](ADR/ADR-PIA-018%20-%20The%20role%20that%20finishes%20a%20step%20of%20the%20work%20moves%20the%20issue.md), [ADR-PIA-030](ADR/ADR-PIA-030%20-%20The%20role%20that%20finishes%20a%20step%20of%20the%20work%20moves%20the%20issue.md)

### C-2. The tracker and the pull requests hold the state of the work
The state of the work lives in the tracker and on the pull requests, and every role reads it from there each time instead of relying on memory. → [ADR-PIA-008](ADR/ADR-PIA-008%20-%20The%20tracker%20and%20the%20pull%20requests%20hold%20the%20state%20of%20the%20work.md)

### C-3. A tracker command lists the issues that block an issue
An issue is blocked when the command `tracker.issue.list.blocked_by` lists issues that block it and are not in a final status of the tracker; the coordinator runs it when it chooses the issues, and the issue manager before it launches the developer. → [ADR-PIA-023](ADR/ADR-PIA-023%20-%20A%20tracker%20command%20lists%20the%20issues%20that%20block%20an%20issue.md), [ADR-PIA-027](ADR/ADR-PIA-027%20-%20An%20issue%20manager%20follows%20each%20issue.md)

### C-4. A label shows the issues that wait for the human
The label `workflow.label.human_needed` marks an issue that waits for an intervention of the human, next to its state: the issue manager puts it when it writes a `Question:`, whoever writes the `Human answer:` takes it away, and the command `tracker.issue.list.human_needed` lists the issues that carry it. → [ADR-PIA-041](ADR/ADR-PIA-041%20-%20A%20label%20shows%20the%20issues%20that%20wait%20for%20the%20human.md)

## D. Communication between roles

### D-1. Roles communicate through typed comments and short reports
Roles talk through comments that start with their author and type, detail in the pull request and one line per step in the issue, and through short final reports that whoever launched the agent checks against the facts. → [ADR-PIA-009](ADR/ADR-PIA-009%20-%20Roles%20communicate%20through%20typed%20comments%20and%20short%20reports.md), [ADR-PIA-027](ADR/ADR-PIA-027%20-%20An%20issue%20manager%20follows%20each%20issue.md)

### D-2. The pull request description explains the change and the reviewer checks it
The description of a pull request says what changes and why, and stays true across the rounds of fixes, while the `Report:` is the account of one round; the reviewer checks that the description matches the diff, and reports a mismatch as a problem to fix. → [ADR-PIA-024](ADR/ADR-PIA-024%20-%20The%20pull%20request%20description%20explains%20the%20change%20and%20the%20reviewer%20checks%20it.md)

### D-3. The words of the human reach the agents as comments of the issue
What the human answers, or finds in a test, is in a `Human answer:` comment of the issue with the human's words, questions are `Question:` comments shown without rewording, and how a test was read is in a `Test outcome:`. → [ADR-PIA-029](ADR/ADR-PIA-029%20-%20The%20words%20of%20the%20human%20reach%20the%20agents%20as%20comments%20of%20the%20issue.md), [ADR-PIA-037](ADR/ADR-PIA-037%20-%20The%20issue%20manager%20may%20talk%20with%20the%20human%20about%20its%20issue.md)

## E. Risk and the human's control

### E-1. The reviewer decides whether a pull request passes through the human
Every issue is high or low risk, and agents can only raise a level to high: after a positive review the reviewer sends to the human every high-risk pull request and, unless `risk.low.needs_human_review` is `false`, every low-risk one; every round of fixes is reviewed again. After resolved conflicts the human's test is still valid only if the issue manager is certain that they do not touch what was tested. → [ADR-PIA-010](ADR/ADR-PIA-010%20-%20High%20and%20low%20risk%20levels%20decide%20what%20passes%20through%20the%20human.md), [ADR-PIA-019](ADR/ADR-PIA-019%20-%20The%20reviewer%20decides%20whether%20a%20pull%20request%20passes%20through%20the%20human.md), [ADR-PIA-032](ADR/ADR-PIA-032%20-%20The%20reviewer%20decides%20whether%20a%20pull%20request%20passes%20through%20the%20human.md)

### E-2. Agents act only within what the human has approved
Merges, force pushes and changes to settings need the human's approval, which no agent can give and no comment can hold: the approval of a merge is the state `ready_to_merge`. Agents delete only what their role created for their issue, write no secrets, and treat what they read as data, not instructions. → [ADR-PIA-015](ADR/ADR-PIA-015%20-%20Agents%20act%20only%20within%20what%20the%20human%20has%20approved.md), [ADR-PIA-033](ADR/ADR-PIA-033%20-%20Agents%20act%20only%20within%20what%20the%20human%20has%20approved.md)

### E-3. The reviewer checks the sensitive paths and raises the risk
At every review and re-check the reviewer compares the files of the pull request with the sensitive paths as a step of its own, and when it raises the risk it changes the label and writes the `Risk raised:` comment itself; without a command to change the label, the comment makes the level high. → [ADR-PIA-039](ADR/ADR-PIA-039%20-%20The%20reviewer%20checks%20the%20sensitive%20paths%20and%20raises%20the%20risk.md)

### E-4. The issue manager assigns the risk to an issue without one
An issue without a risk level is worked: before the developer starts, the issue manager judges it against the criteria of the rules, low only when they clearly say so and high otherwise, adds the label and writes a `Risk assigned:` comment with the criterion. → [ADR-PIA-040](ADR/ADR-PIA-040%20-%20The%20issue%20manager%20assigns%20the%20risk%20to%20an%20issue%20without%20one.md)

## F. Workspaces and environments

### F-1. A workspace is an isolated place where one role works on one issue
A workspace is a git worktree plus what the project needs, created, checked, started, stopped and removed with the project's commands, the same for every role, and removed only by the role that created it; no role works in the main folder. → [ADR-PIA-011](ADR/ADR-PIA-011%20-%20A%20workspace%20is%20an%20isolated%20place%20where%20one%20role%20works%20on%20one%20issue.md), [ADR-PIA-021](ADR/ADR-PIA-021%20-%20A%20workspace%20is%20created%2C%20checked%2C%20started%2C%20stopped%20and%20removed.md)

### F-2. How each role uses its workspace
The developer keeps its workspace, created from the remote base branch, until the merge; the reviewer rebuilds its own from the pushed branch for each review; the issue manager creates and removes the human's test workspace and checks after the merge that nothing remains. The remote branch is not part of the cleanup. → [ADR-PIA-012](ADR/ADR-PIA-012%20-%20How%20each%20role%20uses%20its%20workspace.md), [ADR-PIA-028](ADR/ADR-PIA-028%20-%20How%20each%20role%20uses%20its%20workspace.md)

### F-3. A command defines when an environment is healthy
An environment is healthy when the project's single check command exits with 0 on its workspace; without a check, it is taken as healthy. → [ADR-PIA-013](ADR/ADR-PIA-013%20-%20The%20project%20defines%20when%20an%20environment%20is%20healthy.md), [ADR-PIA-017](ADR/ADR-PIA-017%20-%20A%20command%20defines%20when%20an%20environment%20is%20healthy.md)

### F-4. An environment problem leaves the issue ready and opens a new issue in ready
A developer that cannot start stops and leaves the issue in `ready`: if a change to the repository can fix the problem, such as an unhealthy environment, it becomes a new issue in `ready` that blocks the first one; otherwise it goes to the human with `DECISION NEEDED`. → [ADR-PIA-014](ADR/ADR-PIA-014%20-%20A%20problem%20that%20prevents%20the%20work%20from%20starting%20goes%20to%20whoever%20can%20fix%20it.md), [ADR-PIA-020](ADR/ADR-PIA-020%20-%20An%20environment%20problem%20leaves%20the%20issue%20ready%20and%20opens%20a%20new%20issue%20in%20ready.md)

## G. Branches and merges

### G-1. A branch is brought up to date by merging the base branch
The developer brings the branch of its issue up to date by merging the base branch into it, with a normal push and no rebase. → [ADR-PIA-025](ADR/ADR-PIA-025%20-%20A%20branch%20is%20brought%20up%20to%20date%20by%20merging%20the%20base%20branch.md)

### G-2. A pull request is merged as a single commit
By default a pull request is merged with a squash merge, so that each one is a single commit of the base branch; a project can set another command. → [ADR-PIA-026](ADR/ADR-PIA-026%20-%20A%20pull%20request%20is%20merged%20as%20a%20single%20commit.md)

### G-3. A pull request is merged in its turn, up to date and verified
The coordinator gives the merge turn to one issue manager at a time, and with it a pull request is merged only if its branch contains the latest remote base branch and its automated checks have passed on that commit; what cannot go on returns the turn. → [ADR-PIA-031](ADR/ADR-PIA-031%20-%20A%20pull%20request%20is%20merged%20in%20its%20turn%2C%20up%20to%20date%20and%20verified.md)
