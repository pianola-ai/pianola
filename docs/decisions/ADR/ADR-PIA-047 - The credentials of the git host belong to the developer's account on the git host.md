# ADR-PIA-047 - The credentials of the git host belong to the developer's account on the git host
- **Status:** Accepted
- **Date:** 2026-12-09
- **Relations:** none

## Context
On GitHub the account of the factory is a GitHub App of the developer ([ADR-PIA-046](ADR-PIA-046%20-%20The%20roles%20act%20on%20the%20git%20host%20with%20the%20account%20configured%20for%20the%20factory.md)). An App is registered on the account that owns the repository and is installed once on that account, for the repositories the developer chooses: every project of the same account uses the same App, with the same private key. The credentials of the tracker live in each project ([ADR-PIA-042](ADR-PIA-042%20-%20The%20credentials%20of%20the%20tracker%20are%20local%20to%20each%20developer.md)): the same rule would copy the key into every project of the account, and changing it would mean updating every copy.

## Decision
The credentials of the git host live in a folder of the developer for each account of the git host, outside every repository: `~/.config/pianola/github/<account>/` for GitHub. The account of a project is the owner of its remote `origin`. A new project of an account that already has its App only adds its repository to the installation.

## Consequences
- The folder holds the private key of the App, readable only by the developer, the ids of the App, of its installation and of its bot, none of them a secret, and the cache of the installation token.
- The setup registers the App only for an account that has none, and otherwise points the human to the installation. It needs the remote `origin`: a project without it gets the credentials of the git host when the setup runs again.
- The credentials of the tracker stay in the project.
