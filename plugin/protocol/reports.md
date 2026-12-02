# Final reports

The final message of an agent is read by whoever launched it, not by the human: the issue manager reads the reports of the developer and of the reviewer, the coordinator those of the issue manager. The file of each agent says what it contains and how many lines it may have at most.

- **The detail lives in the comments** of the pull request and of the issue, not in the report.
- **An environment problem:** if the environment of the workspace is not healthy when the work starts, the first line of the report is `ENVIRONMENT PROBLEM: <what is failing>`, followed by the evidence (the output of the check). The issue manager passes it on, and the coordinator deals with it.
- **A decision for the human:** if a decision belongs to the human, or something the agent needs is missing, the first line of the report is `DECISION NEEDED: <question>`. Whoever launched the agent looks for this marker.
- **The outcome of an issue manager:** the first line of its report is always one of these:

| First line | Meaning |
|------------|---------|
| `WAITING FOR HUMAN TEST:` | the issue is in `human_review` and its test can be presented to the human; the report says if the test workspace has problems |
| `READY TO MERGE:` | the issue is in `ready_to_merge` and waits for the merge turn |
| `MERGE TURN RETURNED: <reason>` | it had the merge turn and did not merge |
| `DECISION NEEDED: <question>` | the issue needs the human |
| `ENVIRONMENT PROBLEM: <what is failing>` | the environment must be fixed first |
| `CONCLUDED:` | the pull request is merged and the cleanup is finished |

The reason of `MERGE TURN RETURNED:` starts with one of these, and the detail follows:

| Reason | Meaning |
|--------|---------|
| `checks too slow` | the automated checks did not finish in time |
| `checks failed` | an automated check failed |
| `merge refused` | the git host did not merge the pull request |
| `not ready to merge` | the issue is not in `ready_to_merge`, for example because the human moved it to test the pull request |
| `fixes needed` | the reviewer found problems in the resolved conflicts: the issue is in `changes_requested` |
| `human test needed` | the resolved conflicts require a new test by the human |
| `question` | there is a `Question:` for the human |
| `error` | a step of the merge turn could not be carried out |
