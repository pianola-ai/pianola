# Comment protocol

Every comment, in the issue and in the pull request, starts with the author in square brackets, then the comment type, then a colon: `[Developer] PR in review: ...`.
Where the place renders markdown (the pull request) the author is bold: `**[Developer]**`. Where it does not (see the tracker profile), it is plain text.
The free text after the colon follows `language.texts` from the project file, like the descriptions of pull requests. The author and the type are always in English.

| Type | Author | Where | Content |
|------|--------|-------|---------|
| Functional variation | Developer | issue | what changed with respect to the issue, why, which acceptance criteria are affected |
| Report | Developer | pull request | what was done, files touched, tests run, what was not verified, open questions |
| PR in review | Developer | issue | one line with the link to the pull request |
| Fixes | Developer | pull request | point by point answer to the reviewer's findings: what was fixed and where |
| Review response | Developer | issue | one line summary and the link to the developer's comment in the pull request |
| To test | Developer | issue | what the user can try by hand, in the format below |
| Review | Reviewer | pull request | the report of the review, in the format below |
| Review done | Reviewer | issue | one line: the outcome and the link to the review comment in the pull request |
| Re-check | Reviewer | pull request | for each point reported before, whether it is resolved, in the format below |
| Re-check done | Reviewer | issue | one line: the outcome and the link to the re-check comment in the pull request |
| Blocked by | Coordinator | issue | one line: the issue that blocks this one and why |
| Risk raised | Coordinator | issue | one line: why the risk of the pull request is high |
| Merged | Coordinator | issue | one line with the pull request that was merged |
| Cleanup done | Coordinator | issue | one line, written after checking that nothing remains |

## To test

The comment starts with `[Developer] To test:` followed by the issue reference and the pull request, for example `[Developer] To test: XXX-24, PR #109`. Then, in this order:

- **Before starting:** data or commands to prepare (for example creating an administrator with a console command). Only if needed.
- **Numbered steps:** for each step, where to go (a route or a screen), what to do, which values to enter and what must be seen.
- **Negative cases:** from one to three (wrong data, access denied, and the like), each with what must be seen.
- **Effects to check:** where to look for the consequences (for example the emails sent, an administrator page).
- **What cannot be tried yet:** and why (for example features that arrive with other issues).

When a later change alters the steps, a new `To test:` comment is written. The latest one counts.

## Review

The comment starts with `[Reviewer] Review:` followed by the issue reference, the pull request and the risk level, for example `[Reviewer] Review: XXX-24, PR #109, risk high`. It is published even when everything is fine. Then, in this order:

- **Outcome:** one line, `No issues` (for example "LGTM") or `Needs fixes`. These two phrases are always in English: the coordinator reads them.
- **Blocking:** each problem with the file and the reason, or `None`.
- **Should fix:** each problem with the file and the reason.
- **Notes:** anything else worth saying.
- **Raise to high risk:** yes or no, with the reason.
- **Verified** and **Not verified:** what you checked and what you did not.

## Review done

`[Reviewer] Review done: <outcome>, details in PR #<n>: <link to the review comment>`. The outcome is `No issues` or `Needs fixes`, always in English. If the reviewer prepared an environment for the user to test the change by hand, the line ends with `To test it: <command to start it>`.

## Re-check

The comment starts with `[Reviewer] Re-check:` followed by the issue reference and the pull request, for example `[Reviewer] Re-check: XXX-24, PR #109`. Then, in this order:

- **Outcome:** one line, `No issues` or `Needs fixes`, always in English.
- **Points reported:** each point of the previous review, with `resolved` or `not resolved` and the reason.
- **New problems:** problems introduced by the fixes, or `None`.
- **Raise to high risk:** yes or no, with the reason.

## Re-check done

`[Reviewer] Re-check done: <outcome>, details: <link to the re-check comment>`. It ends like a `Review done:` line, with `To test it: <command to start it>`, when an environment for the user was prepared.

## Coordinator comments

- `[Coordinator] Blocked by: <issue reference>, <reason>`, written in an issue that cannot go forward until another issue is done, for example an environment problem.
- `[Coordinator] Risk raised: <reason>`, written in the issue, together with the change of the label, when a pull request becomes high risk because of its files or the reviewer's judgment.
- `[Coordinator] Merged: PR #<n>`, written in the issue when the pull request is merged.
- `[Coordinator] Cleanup done:`, written in the issue after checking that no worktree, branch or environment of the issue remains.
