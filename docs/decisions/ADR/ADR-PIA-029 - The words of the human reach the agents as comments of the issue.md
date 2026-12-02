# ADR-PIA-029 - The words of the human reach the agents as comments of the issue
- **Status:** Accepted
- **Date:** 2026-12-02
- **Relations:** none
- **See:** [README](../../../README.md)

## Context
What the human says in conversation, an answer or a problem found in a test, reaches only the coordinator, the agent that talks to the human. It is needed by the issue manager and the developer, and by whoever resumes the issue later, without the context of who worked on it before ([ADR-PIA-027](ADR-PIA-027%20-%20An%20issue%20manager%20follows%20each%20issue.md)). The state of the work lives in the tracker and on the pull requests ([ADR-PIA-008](ADR-PIA-008%20-%20The%20tracker%20and%20the%20pull%20requests%20hold%20the%20state%20of%20the%20work.md)).

An agent that passes these words on can change their meaning, and turn an answer into what it understood.

## Decision
The dialogue between an issue and the human passes through typed comments of the issue ([ADR-PIA-009](ADR-PIA-009%20-%20Roles%20communicate%20through%20typed%20comments%20and%20short%20reports.md)):

- **Question:** a `Question:` comment of the issue manager. The coordinator shows it to the human without rewording it.
- **Answer:** what the human answers, or finds in a test, is in a `Human answer:` comment with the human's words. The coordinator writes it when the human speaks to it, and the issue manager when the human writes in the tracker. A comment without an author counts as written by the human.
- **Reading of a test:** how the issue manager read the outcome of the human's test is in a `Test outcome:` comment, written before the fixes start.

## Consequences
- The words of the human stay apart from what the agents understood, and any agent can resume the issue from its comments.
- An agent that forgets its author would be taken for the human.
- The changes are part of PIA-17: `plugin/protocol/comments.md`, `plugin/agents/issue-manager.md`, `plugin/skills/coordinate/SKILL.md`.
