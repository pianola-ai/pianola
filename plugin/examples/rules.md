# Rules
Example of `.software-factory/rules.md`. The rules come from a real project, with its names replaced by the project key `XXX`. The sections are the ones that `protocol/project-file.md` lists: an agent reads "All agents" and the section of its role.

## All agents
- Code and comments in English; documents and interface in Italian; text files in UTF-8.
- Every business rule has a test whose name carries the rule number (for example "R3").
- No customer parameter is hard-coded in the code.
- The domain rules are in `docs/`.
- Issues are cited with the key `XXX-N`.

## Coordinator
- The issues that are not for the agents, such as the prerequisites that the customer provides, are reminded to the user.
- The user authorized the automatic merge of the low-risk pull requests after the automated checks. The repository allows merge commits and rebase merges but not squash merges, and the host's own auto-merge is off: the coordinator runs the merge itself once the checks pass.
- Issues that touch the same files (security configuration, Compose files) must not run together. The conflict is declared with a `Blocks` link between the two issues, like the other dependencies, never with labels or lines of text.

## Developer
- The Docker stacks you start are called `xxx-<number>-<name>-build`, and the ports are assigned by `tools/issue_env.py`. For manual commands use `docker compose -p xxx-<number>-<name>-build --env-file .env.local ...` inside your worktree, so that Compose reads the right ports.

## Reviewer
- The migrations go up, down and up again.

## Risk
High:
- personal data, passwords, access, security
- database migrations and constraints, non-reversible operations
- concurrency and rules across several aggregates
- production: infrastructure, deployment, secrets, backups
- texts that reach the end users (emails, privacy notice)
- foundations on which many other issues rely

Low: the rest (read-only pages, lists, small rules with clear tests, tools).

Sensitive paths: migrations, security configuration, Compose files, workflows, environment files.
