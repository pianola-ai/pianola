# Final reports

The final message of an agent is read by the coordinator, not by the human. The file of each agent says what it contains and how many lines it may have at most.

- **The detail lives in the comments** of the pull request and of the issue, not in the report.
- **An environment problem:** if the environment of the workspace is not healthy when the work starts, the first line of the report is `ENVIRONMENT PROBLEM: <what is failing>`, followed by the evidence (the output of the check). The coordinator deals with it.
- **A decision for the human:** if a decision belongs to the human, or something the agent needs is missing, the first line of the report is `DECISION NEEDED: <question>`. The coordinator looks for this marker.