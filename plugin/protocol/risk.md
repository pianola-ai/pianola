# Risk levels

Every issue has a risk level, `high` or `low`, assigned when the issue is written. The coordinator passes it to the reviewer.

- **high:** a mistake here is costly or hard to undo. The human looks at the pull request personally.
- **low:** everything else.

The criteria that decide the level of an issue, and the paths that count as sensitive, are in the rules file, section "Risk".

## Raising the risk

The risk of a pull request can be raised from low to high, never the other way:
- a low-risk pull request that touches a sensitive path becomes high risk
- a reviewer who suspects a problem that the criteria call high risk raises it

The reviewer says in its report whether the risk of the pull request must be raised, and why.

## How the level is recorded

- The level of an issue is its label: `risk.low.label` or `risk.high.label` of the config file. It is assigned when the issue is written.
- A raise changes the label to high, and the coordinator writes a `Risk raised:` comment in the issue with the reason.
- Only the human changes a label from high back to low.

## What the level changes

After a positive review, the reviewer decides whether the pull request needs the human:
- a high-risk pull request always needs the human: the reviewer moves the issue to `human_review`
- a low-risk pull request needs the human when the key `risk.low.needs_human_review` of the config file is `true`, its default: the reviewer moves the issue to `human_review`; when the key is `false`, to `ready_to_merge`

In `human_review` the human tests the change by hand and moves the issue to `ready_to_merge` or to `changes_requested`. In `ready_to_merge` the coordinator merges the pull request once the automated checks pass, at any risk level. After every round of fixes the reviewer checks the pull request again, at any risk level.

The level that counts is the one after any raise.
