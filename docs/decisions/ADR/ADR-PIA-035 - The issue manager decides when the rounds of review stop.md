# ADR-PIA-035 - The issue manager decides when the rounds of review stop
- **Status:** Accepted
- **Date:** 2026-12-02
- **Relations:** none
- **See:** [README](../../../README.md)

## Context
After every round of fixes the reviewer checks the pull request again ([ADR-PIA-032](ADR-PIA-032%20-%20The%20reviewer%20decides%20whether%20a%20pull%20request%20passes%20through%20the%20human.md)). Two agents can go on without agreeing, or with each fix opening a new problem, and nobody but the human notices the cost. Whoever decides to stop must see all the rounds, and the issue manager does ([ADR-PIA-027](ADR-PIA-027%20-%20An%20issue%20manager%20follows%20each%20issue.md)).

## Decision
The issue manager judges the rounds before each new one, reading the comments, and stops with a `Question:` to the human in two cases:

- **The limit:** the developer has addressed `coordination.max_review_rounds` reviews and the review is still not positive. The count starts again at each intervention of the human that puts the work in motion. The fixes the human asked for and bringing the branch up to date do not count.
- **No convergence:** a fix undoes an earlier one, or each review finds new problems of the same kind. The limit does not have to be reached.

## Consequences
- The cost of a pull request without agreement is bounded.
- The limit is a number and the lack of convergence is a judgment: the limit is the guarantee when the judgment fails.
- The human can let the work go on after the limit with an answer.
- The changes are part of PIA-17: `plugin/agents/issue-manager.md`, `plugin/protocol/config.schema.json`.
