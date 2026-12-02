# ADR-PIA-003 - Developer and reviewer are subagents defined by the plugin
- **Status:** Superseded by [ADR-PIA-027](ADR-PIA-027%20-%20An%20issue%20manager%20follows%20each%20issue.md)
- **Date:** 2026-11-24
- **Relations:** none
- **See:** [README](../../../README.md)

## Context
The developer and the reviewer, defined in [ADR-PIA-001](ADR-PIA-001%20-%20The%20roles%20of%20the%20factory.md), work each in its own context. The coordinator runs in the human's session and is woken up when they end, as in [ADR-PIA-002](ADR-PIA-002%20-%20The%20coordinator%20runs%20in%20the%20human%27s%20session.md). Each of them follows a long procedure that must be the same every time it runs.

## Decision
The developer and the reviewer are agent types defined by the plugin. The coordinator launches them as subagents, in the background, and gives each one a short assignment: the issue and what is to be done with it. The procedure lives in the definition of the agent type, together with its default model. If the two agent types are not available, the coordinator stops and tells the human: it does not replace them with a generic agent and a procedure written in the prompt.

## Consequences
- Changing how the developer or the reviewer works means changing its definition, not the coordinator.
- Several developers and reviewers can work at the same time while the coordinator keeps going.
- Nothing to change outside the register: the decision describes the current state.
