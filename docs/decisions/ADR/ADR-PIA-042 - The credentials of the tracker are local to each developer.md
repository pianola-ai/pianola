# ADR-PIA-042 - The credentials of the tracker are local to each developer
- **Status:** Accepted
- **Date:** 2026-12-07
- **Relations:** none

## Context
The roles act on the tracker through commands ([ADR-PIA-005](ADR-PIA-005%20-%20Profiles%20give%20the%20defaults%20of%20each%20tracker%20and%20pull%20request%20host.md)), and an account of the tracker has a token, which is a secret. The config file is shared by everyone who works on the project ([ADR-PIA-016](ADR-PIA-016%20-%20The%20project%20configuration%20is%20a%20config%20file%20and%20a%20rules%20file.md)).

## Decision
The credentials of the tracker live in `.pianola/local/`, in the main checkout of the project, excluded from git, one set for each developer. The roles find them from any workspace. Environment variables, when set, replace them, for a pipeline. What belongs to the project, such as the site of the tracker and its id, stays in the config file.

## Consequences
- The token is a file in clear text, readable only by the developer's user. A token in the system keychain would need a dependency outside the standard library.
- The setup checks that `.pianola/local/` is excluded from git, creates the file of the credentials, and leaves the token for the human to write. No agent reads or prints it.
- New keys of the config file: `tracker.site`, `tracker.cloud_id`.
