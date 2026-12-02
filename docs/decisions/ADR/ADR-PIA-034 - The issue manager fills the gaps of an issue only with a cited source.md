# ADR-PIA-034 - The issue manager fills the gaps of an issue only with a cited source
- **Status:** Accepted
- **Date:** 2026-12-02
- **Relations:** none
- **See:** [README](../../../README.md)

## Context
An issue may leave open something the developer needs. Stopping for each gap costs the human an answer that the project often already holds; letting an agent choose puts in the code choices that nobody made. The issue manager follows one issue and knows its story ([ADR-PIA-027](ADR-PIA-027%20-%20An%20issue%20manager%20follows%20each%20issue.md)).

## Decision
The issue manager completes what an issue leaves open only with an answer that can be derived from something that exists, and that it cites: the project's rules and documents, a recorded decision, an answer by the human, the existing code. It writes it in a `Clarification:` comment with its source. The text of the issue stays as it is, and the clarifications complete its acceptance criteria.

Without a source to cite, the answer is a new choice and belongs to the human, even when it is small: the issue manager asks it with a `Question:` ([ADR-PIA-029](ADR-PIA-029%20-%20The%20words%20of%20the%20human%20reach%20the%20agents%20as%20comments%20of%20the%20issue.md)). The same rule holds for a disagreement between the developer and the reviewer.

What the human asks for after a test is a source too. A new requirement that fits the pull request is done in it; one that is work of its own, or contradicts the issue, becomes a `Question:`.

## Consequences
- The criterion is whether the source exists, which can be checked, and not how important the gap seems.
- The human is asked small things when nothing in the project answers them; writing the answer in the project's documents avoids the next question.
- The changes are part of PIA-17: `plugin/agents/issue-manager.md`, `plugin/protocol/comments.md`, `plugin/agents/developer.md`, `plugin/agents/reviewer.md`.
