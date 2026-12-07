# ADR-PIA-043 - The roles act on the tracker with the account configured for the factory
- **Status:** Accepted
- **Date:** 2026-12-07
- **Relations:** none

## Context
The words of the human reach the agents as comments of the issue, and a comment without an author prefix counts as written by the human ([ADR-PIA-029](ADR-PIA-029%20-%20The%20words%20of%20the%20human%20reach%20the%20agents%20as%20comments%20of%20the%20issue.md)). When the commands of the tracker act with the account the human uses, the tracker shows everything as the human's: only the prefix tells an agent's comment from the human's, and any agent can write any prefix. The coordinator runs in the human's session ([ADR-PIA-002](ADR-PIA-002%20-%20The%20coordinator%20runs%20in%20the%20human%27s%20session.md)), so the process a role runs in does not tell who acts.

## Decision
Every role, the coordinator included, acts on the tracker with the account of the credentials of [ADR-PIA-042](ADR-PIA-042%20-%20The%20credentials%20of%20the%20tracker%20are%20local%20to%20each%20developer.md). It can be an account dedicated to the factory, or the developer's own.

## Consequences
- With a dedicated account, the tracker shows which changes the factory made, and a comment of the human's account comes from the human.
- The commands of the profile take the account from those credentials, not from a tool signed in on the machine. The Jira profile moves from `acli` to a script of the plugin, `plugin/scripts/jira`, on the REST API.
- The git host keeps acting with the account signed in on the machine.
