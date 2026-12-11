# ADR-PIA-050 - The roles act on GitHub Issues as the GitHub App of the git host
- **Status:** Accepted
- **Date:** 2026-12-11
- **Relations:** none
- **See:** [README](../../../README.md)

## Context
The roles act on the tracker with the account configured for the factory, so that the tracker tells the factory's changes from the human's ([ADR-PIA-043](ADR-PIA-043%20-%20The%20roles%20act%20on%20the%20tracker%20with%20the%20account%20configured%20for%20the%20factory.md)). On GitHub the factory's account on the git host is a GitHub App of the developer ([ADR-PIA-046](ADR-PIA-046%20-%20The%20roles%20act%20on%20the%20git%20host%20with%20the%20account%20configured%20for%20the%20factory.md)), but the GitHub Issues tracker profile still called `gh` directly: on a project whose issues live on GitHub, comments, labels and transitions showed as the developer's, and only the prefix of a comment told an agent's words from the human's.

On GitHub the issues and the pull requests belong to the same repository, and the App the setup registers for the git host can be given access to the issues of that repository. An account of its own for the tracker would mean a second set of credentials for the same repository.

## Decision
When the tracker is GitHub Issues, every role acts on the issues as the GitHub App of the git host: the commands of the profile run `gh` through the script of the GitHub git host profile, with the token of the App, and `tracker.identity` prints its bot.

## Consequences
- On GitHub Issues, comments, labels and transitions are written by the bot of the App, and a comment of the developer's account comes from the human.
- The tracker has no credentials of its own on GitHub Issues: it uses those of the git host, in the developer's folder for the account that owns the repository ([ADR-PIA-047](ADR-PIA-047%20-%20The%20credentials%20of%20the%20git%20host%20belong%20to%20the%20developer%27s%20account%20on%20the%20git%20host.md)), not in `.pianola/local/` ([ADR-PIA-042](ADR-PIA-042%20-%20The%20credentials%20of%20the%20tracker%20are%20local%20to%20each%20developer.md)). `gh` no longer needs to be logged in.
- The GitHub Issues tracker profile depends on the GitHub git host profile: the setup sets the App up once, with the git host, when both profiles are GitHub.
- Commands of `tracker.*` written in the config file of an existing project that call `gh` directly keep acting with the developer's account: the changelog of the plugin has a section "Upgrading" for them, and the setup run again proposes the new commands.
