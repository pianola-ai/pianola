# ADR-PIA-024 - The pull request description explains the change and the reviewer checks it
- **Status:** Accepted
- **Date:** 2026-11-27
- **Relations:** none
- **See:** none

## Context
By [ADR-PIA-009](ADR-PIA-009%20-%20Roles%20communicate%20through%20typed%20comments%20and%20short%20reports.md), the technical detail of the work lives in the pull request, in typed comments. The developer writes two texts there: the description of the pull request and the `Report:` comment. The content of the `Report:` is fixed, the content of the description is not, so the two texts can say the same things, and nobody checks that the description is true. The description is what a reader of the pull request finds first, also after the merge, when the comments of each round of work are no longer current.

## Decision
The description of a pull request explains the change to whoever reads the pull request, also after the merge: what changes and why. The developer keeps it true when the fixes of a review change what the pull request does. The `Report:` comment is the account of one round of work: the tests run, what was not verified and the open questions.

The reviewer reads the description, in the review and in every re-check, and checks that it matches the diff, leaving out no change and claiming nothing the diff does not do, and that it follows the writing rules of the profiles. A description that does not match the diff is a problem to fix, not a blocking one.

## Consequences
- `plugin/agents/developer.md` says what the description and the `Report:` contain, and asks to update the description in the fixes: changed together with the decision.
- `plugin/agents/reviewer.md` reads the description with `git_host.pr.read` in the review and in the re-check, and lists it among what it checks: changed together with the decision.
- The `Report:` no longer lists what the developer did and the files touched: they are in the description and in the diff.
- A pull request opened before the decision may have a description that the reviewer reports under "Should fix" in its next round.
