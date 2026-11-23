# Risk levels

Every issue has a risk level, `hot` or `cold`, assigned when the issue is written. The coordinator passes it to the reviewer.

- **hot:** a mistake here is costly or hard to undo. The user looks at the pull request personally.
- **cold:** everything else.

The criteria that decide the level of an issue, and the paths that count as sensitive, are in the body of the project file, section "Risk".

## Promotion

A pull request can be promoted from cold to hot, never the other way:
- a cold pull request that touches a sensitive path becomes hot
- a reviewer who suspects a problem that the criteria call hot promotes it

The reviewer says in its report whether the pull request must be promoted, and why.

## How the level is recorded

- The level of an issue is its label. It is assigned when the issue is written.
- A promotion changes the label to hot, and the coordinator writes a `Promoted to hot:` comment in the issue with the reason.
- Only the user changes a label from hot back to cold.

## What the level changes

After a positive review:
- a hot pull request waits for the user (state `human_review`), who tests it by hand and merges it
- a cold pull request does not go through the user's review (state `ready_to_merge`): the coordinator can merge it once the automated checks pass, if the project allows it

The level that counts is the one after any promotion.
