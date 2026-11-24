# Risk levels

Every issue has a risk level, `high` or `low`, assigned when the issue is written. The coordinator passes it to the reviewer.

- **high:** a mistake here is costly or hard to undo. The human looks at the pull request personally.
- **low:** everything else.

The criteria that decide the level of an issue, and the paths that count as sensitive, are in the body of the project file, section "Risk".

## Raising the risk

The risk of a pull request can be raised from low to high, never the other way:
- a low-risk pull request that touches a sensitive path becomes high risk
- a reviewer who suspects a problem that the criteria call high risk raises it

The reviewer says in its report whether the risk of the pull request must be raised, and why.

## How the level is recorded

- The level of an issue is its label. It is assigned when the issue is written.
- A raise changes the label to high, and the coordinator writes a `Risk raised:` comment in the issue with the reason.
- Only the human changes a label from high back to low.

## What the level changes

After a positive review:
- a high-risk pull request waits for the human (state `human_review`), who tests it by hand and merges it
- a low-risk pull request does not go through the human's review (state `ready_to_merge`): the coordinator can merge it once the automated checks pass, if the project allows it

The level that counts is the one after any raise.
