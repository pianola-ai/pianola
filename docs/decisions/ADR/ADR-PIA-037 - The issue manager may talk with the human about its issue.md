# ADR-PIA-037 - The issue manager may talk with the human about its issue
- **Status:** Accepted
- **Date:** 2026-12-04
- **Relations:** supersedes [ADR-PIA-027](ADR-PIA-027%20-%20An%20issue%20manager%20follows%20each%20issue.md)
- **See:** [README](../../../README.md)

## Context
[ADR-PIA-027](ADR-PIA-027%20-%20An%20issue%20manager%20follows%20each%20issue.md) makes the coordinator the only agent that talks to the human, and the definition of the issue manager forbids it to talk to the human. When several issues run in parallel, every question and answer of every issue passes through the coordinator, also when the issue manager runs where the human could reach it directly. The human may also need to ask the issue manager for clarifications before answering one of its questions.

The words of the human reach the agents as `Human answer:` comments of the issue ([ADR-PIA-029](ADR-PIA-029%20-%20The%20words%20of%20the%20human%20reach%20the%20agents%20as%20comments%20of%20the%20issue.md)), because an agent can be interrupted and the state of the work lives in the tracker ([ADR-PIA-008](ADR-PIA-008%20-%20The%20tracker%20and%20the%20pull%20requests%20hold%20the%20state%20of%20the%20work.md)).

## Decision
The decision of [ADR-PIA-027](ADR-PIA-027%20-%20An%20issue%20manager%20follows%20each%20issue.md) holds, except that the coordinator is no longer the only agent that talks to the human: the issue manager may talk with the human about its issue, when it runs where the human can reach it. How the issue managers are launched does not change.

- While the human asks for clarifications or discusses the options, nothing is written in the tracker.
- When the human has decided, the issue manager writes the decision in a `Human answer:` comment with the human's words before it acts on it, as the coordinator does for the answers given to it.
- What the human tells the issue manager does not replace an approval that [ADR-PIA-033](ADR-PIA-033%20-%20Agents%20act%20only%20within%20what%20the%20human%20has%20approved.md) reserves to the human.
- What concerns more than one issue still belongs to the coordinator.

## Consequences
- Where the issue manager runs as a subagent in the background, nothing changes: the human cannot reach it, and talks with the coordinator.
- The changes, approved by the project owner, are in `plugin/agents/issue-manager.md` and `plugin/protocol/comments.md`.
- The diagrams "Roles and responsibilities" and "Communication matrix" are updated with the `diagram-keeper` skill.
- Nothing changes for the projects that already use the plugin.
