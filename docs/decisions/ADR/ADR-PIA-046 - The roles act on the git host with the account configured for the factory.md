# ADR-PIA-046 - The roles act on the git host with the account configured for the factory
- **Status:** Accepted
- **Date:** 2026-12-09
- **Relations:** none

## Context
The roles act on the tracker with the account configured for the factory, so that the tracker tells the factory's changes from the human's ([ADR-PIA-043](ADR-PIA-043%20-%20The%20roles%20act%20on%20the%20tracker%20with%20the%20account%20configured%20for%20the%20factory.md)). On the git host they still act with the account signed in on the machine: pull requests, comments, merges, commits and pushes show as the developer's, and so does the merge that only the human may approve ([ADR-PIA-033](ADR-PIA-033%20-%20Agents%20act%20only%20within%20what%20the%20human%20has%20approved.md)).

On GitHub an account is unique across the whole platform: an account dedicated to the factory could belong to one developer only, and every other developer would have to create one. A GitHub App acts as a bot of its own, `<slug>[bot]`, with permissions limited to the repositories where it is installed, and every developer can register one on the account that owns the repository with the manifest flow, without a service to run.

## Decision
Every role acts on the git host with the account of the factory's credentials: pull requests, comments and merges through the commands of `git_host.*`, commits and pushes through the command in `git_host.git`. On GitHub that account is a GitHub App of the developer, registered by the setup with the manifest flow, and the commands of the profile run `gh` and `git` through a script of the plugin that gives them its token. The coordinator checks the account with `git_host.identity` when it starts, as it does for the tracker ([ADR-PIA-045](ADR-PIA-045%20-%20The%20coordinator%20checks%20the%20account%20of%20the%20tracker%20when%20it%20starts.md)), and the reviewer checks that the commits of a pull request are by that account.

## Consequences
- The history of the repository and the pull requests tell the factory's work from the human's.
- New keys of the config file: `git_host.identity` and `git_host.git`, with a default in the GitHub profile.
- The GitHub profile moves to a script of the plugin, `plugin/scripts/github`, which needs `openssl` to sign the requests of the App, because the standard library of Python cannot. The installation token lasts one hour: the script keeps it in a cache and renews it.
- For one command, the script turns an SSH remote of github.com into HTTPS and makes the bot author and committer, without changing the configuration of the repository or of the developer.
- Commands of `git_host.*` written in the config file of an existing project that call `gh` directly keep acting with the developer's account. The migration of existing projects is outside this decision.
- The GitHub tracker profile still calls `gh` directly, so the issues of a project on GitHub Issues stay the developer's.
- Not verified: how the App behaves with the protection rules of the base branch, and the limits of calls of an installation.
