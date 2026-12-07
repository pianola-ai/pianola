# Risk levels

Every issue has a risk level, `high` or `low`, assigned when the issue is written. An issue written without one gets it from the issue manager before the work starts. The issue manager passes the level to the reviewer.

- **high:** a mistake here is costly or hard to undo. The human looks at the pull request personally.
- **low:** everything else.

The criteria that decide the level of an issue, and the paths that count as sensitive, are in the rules file, section "Risk".

## Raising the risk

The risk of a pull request can be raised from low to high, never the other way:
- a low-risk pull request that touches a sensitive path becomes high risk
- a reviewer who suspects a problem that the criteria call high risk raises it

The reviewer checks the sensitive paths, as a check of its own at every review and re-check, and raises the risk itself.

## How the level is recorded

- The level of an issue is its label: `risk.low.label` or `risk.high.label` of the config file. It is assigned when the issue is written.
- When the issue has no label, the issue manager judges it against the criteria of the section "Risk" of the rules file: low only when the criteria clearly say so, high otherwise. It adds the label and writes a `Risk assigned:` comment with the level and the criterion. When the tracker has no command to add the label, the comment alone gives the level until the human adds the label.
- A raise changes the label to high, and the reviewer writes a `Risk raised:` comment in the issue with the reason. When the tracker has no command to change the label, the comment alone makes the level high until the human changes the label.
- Only the human changes a label from high back to low.

## What the level changes

After a positive review, the reviewer decides whether the pull request needs the human:
- a high-risk pull request always needs the human: the reviewer moves the issue to `human_review`
- a low-risk pull request needs the human when the key `risk.low.needs_human_review` of the config file is `true`: the reviewer moves the issue to `human_review`; when the key is `false`, to `ready_to_merge`

In `human_review` the human tests the change by hand and moves the issue to `ready_to_merge` or to `changes_requested`. In `ready_to_merge` the issue manager merges the pull request when it has the merge turn and the automated checks pass, at any risk level. After every round of fixes the reviewer checks the pull request again, at any risk level.

When the conflicts with the base branch are resolved on a pull request in `ready_to_merge`, the reviewer checks it again. If the issue manager says that the human's test is still valid, because the conflicts do not touch what the human tested, a positive re-check brings it back to `ready_to_merge` at any risk level. If the risk is raised in that re-check, the test is no longer valid.

The level that counts is the one after any raise.
