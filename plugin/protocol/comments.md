# Comment protocol

Every comment, in the issue and in the pull request, starts with the author in square brackets, then the comment type, then a colon: `[Developer] PR in review: ...`.
Where the place renders markdown (the pull request) the author is bold: `**[Developer]**`. Where it does not (see the tracker profile), it is plain text.
The free text after the colon follows `language.texts` from the config file, like the descriptions of pull requests. The author and the type are always in English.

| Type | Author | Where | Content |
|------|--------|-------|---------|
| Functional variation | Developer | issue | what changed with respect to the issue, why, which acceptance criteria are affected |
| Report | Developer | pull request | tests run, what was not verified, open questions |
| PR in review | Developer | issue | one line with the link to the pull request |
| Fixes | Developer | pull request | point by point answer to the reviewer's findings: what was fixed and where |
| Review response | Developer | issue | one line summary and the link to the developer's comment in the pull request |
| To test | Developer | issue | what the human can try by hand, in the format below |
| Review | Reviewer | pull request | the report of the review, in the format below |
| Review done | Reviewer | issue | one line: the outcome and the link to the review comment in the pull request |
| Re-check | Reviewer | pull request | for each point reported before, whether it is resolved, in the format below |
| Re-check done | Reviewer | issue | one line: the outcome and the link to the re-check comment in the pull request |
| Clarification | Issue manager | issue | an answer that completes the issue, with its source |
| Question | Issue manager | issue | a question for the human, the options and the recommendation, or why the issue needs the human |
| Human answer | Coordinator, or Issue manager when the human answered to it or in the tracker | issue | what the human answered or found, in the human's words |
| Test outcome | Issue manager | issue | how each point of the human's test was read, and what the developer will do |
| Blocked by | Coordinator | issue | one line: the issue that blocks this one and why |
| Risk assigned | Issue manager | issue | one line: the level given to an issue without one, and the criterion it follows |
| Risk raised | Reviewer | issue | one line: why the risk of the pull request is high |
| Merged | Issue manager | issue | one line with the pull request that was merged |
| Cleanup done | Issue manager | issue | one line, written after checking that nothing remains |

## To test

The comment starts with `[Developer] To test:` followed by the issue reference and the pull request, for example `[Developer] To test: XXX-24, PR #109`. Then, in this order:

- **Before starting:** data or commands to prepare (for example creating an administrator with a console command). Only if needed.
- **Numbered steps:** for each step, where to go (a route or a screen), what to do, which values to enter and what must be seen.
- **Negative cases:** from one to three (wrong data, access denied, and the like), each with what must be seen.
- **Effects to check:** where to look for the consequences (for example the emails sent, an administrator page).
- **What cannot be tried yet:** and why (for example features that arrive with other issues).

When a later change alters the steps or the expected results, a new `To test:` comment is written. The latest one counts.

## Review

The comment starts with `[Reviewer] Review:` followed by the issue reference, the pull request and the risk level, for example `[Reviewer] Review: XXX-24, PR #109, risk high`. It is published even when everything is fine. Then, in this order:

- **Outcome:** one line, `No issues` (for example "LGTM") or `Needs fixes`. These two phrases are always in English: the issue manager reads them.
- **Blocking:** each problem with the file and the reason, or `None`.
- **Should fix:** each problem with the file and the reason.
- **Notes:** anything else worth saying.
- **Raise to high risk:** yes or no, with the reason.
- **Verified** and **Not verified:** what you checked and what you did not.

## Review done

`[Reviewer] Review done: <outcome>, details in PR #<n>: <link to the review comment>`. The outcome is `No issues` or `Needs fixes`, always in English.

## Re-check

The comment starts with `[Reviewer] Re-check:` followed by the issue reference and the pull request, for example `[Reviewer] Re-check: XXX-24, PR #109`. Then, in this order:

- **Outcome:** one line, `No issues` or `Needs fixes`, always in English.
- **Points reported:** each point of the previous review, with `resolved` or `not resolved` and the reason.
- **New problems:** problems introduced by the fixes, or `None`.
- **Raise to high risk:** yes or no, with the reason.

## Re-check done

`[Reviewer] Re-check done: <outcome>, details: <link to the re-check comment>`.

## Risk raised

`[Reviewer] Risk raised: <reason>`, written in the issue, together with the change of the label, when a pull request becomes high risk because of its files or the reviewer's judgment.

## Coordinator and issue manager comments

In issues started with an earlier version of the plugin, `Risk raised`, `Merged` and `Cleanup done` may carry `[Coordinator]`, and `Risk raised` may carry `[Issue manager]`: they count the same.

- `[Coordinator] Blocked by: <issue reference>, <reason>`, written in an issue that cannot go forward until another issue is done, for example an environment problem.
- `[Issue manager] Risk assigned: <level>, <criterion>`, written in an issue that had no risk level, together with the label, before the work starts.
- `[Issue manager] Merged: PR #<n>`, written in the issue when the pull request is merged.
- `[Issue manager] Cleanup done:`, written in the issue after checking that no worktree, branch or environment of the issue remains.
- `[Issue manager] Clarification: <answer>. Source: <source>`. It completes the acceptance criteria of the issue: the developer and the reviewer follow it like them. The source is a rule, a document, a decision, an answer by the human, or a file of the code.
- `[Issue manager] Question: <question>`, with the options and the recommendation. It is open until a `Human answer:` or a comment by the human follows it. The issue manager puts the label `workflow.label.human_needed` together with it: see `states.md`.
- `[Coordinator] Human answer: <the human's words>`, or `[Issue manager] Human answer:` when the human answered to the issue manager. It holds a decision of the human: a conversation in which the human asks for clarifications is not written. Whoever writes it takes away the label `workflow.label.human_needed`.
- `[Issue manager] Test outcome:`, one line for each point: defect, new requirement or misunderstanding, and what the developer will do.

A comment without an agent in square brackets at its start is by the human.
