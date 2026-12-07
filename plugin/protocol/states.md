# Issue states

The coordinator and the issue manager decide what to do from the state of the issue. The plugin uses the abstract states below. Each project maps them to the statuses of its tracker with the keys `workflow.status.<state>` of the config file.

| State             | Meaning                                                                                 |
| ----------------- | --------------------------------------------------------------------------------------- |
| ready             | the issue can be started                                                                |
| in_progress       | a developer is working on the issue                                                     |
| in_review         | the pull request waits for the reviewer                                                 |
| changes_requested | the reviewer or the human found problems to fix                                         |
| human_review      | the review is positive and the pull request waits for the human's test                  |
| ready_to_merge    | the pull request is approved: its issue manager merges it when it has the merge turn and the automated checks pass |
| done              | the pull request is merged                                                              |

Each state is mapped to a tracker status of its own: two states mapped to the same status could not be told apart, because the roles read where an issue stands from the tracker.

## Transitions

An issue is moved by the role that finishes a step of the work, at the moment it finishes it. No other transition is allowed.

| Transition                           | Set by          | When                                                                    |
| ------------------------------------ | --------------- | ----------------------------------------------------------------------- |
| → ready                              | the human       | when it creates the issue                                               |
| → ready                              | the coordinator | when it creates the issue that fixes an environment problem             |
| ready → in_progress                  | the developer   | when it has checked that its workspace is ready and healthy             |
| changes_requested → in_progress      | the developer   | when it starts the fixes                                                |
| in_progress → in_review              | the developer   | when it has opened or updated the pull request                          |
| in_review → changes_requested        | the reviewer    | when it finds problems to fix                                           |
| in_review → human_review             | the reviewer    | when the review is positive and the pull request needs the human        |
| in_review → ready_to_merge           | the reviewer    | when the review is positive and the pull request does not need the human |
| human_review → changes_requested     | the human       | when its test finds a problem                                           |
| human_review → ready_to_merge        | the human       | when its test passes                                                    |
| ready_to_merge → human_review        | the human       | when it wants to test the pull request before it is merged              |
| ready_to_merge → in_review           | the developer   | when, bringing the branch up to date, it has resolved conflicts         |
| ready_to_merge → done                | the issue manager | after it has merged the pull request                                  |

When the human asks the coordinator to make a transition, the transition is still the human's: the coordinator runs it on the human's explicit instruction.

## Labels
A label adds a fact to the state of an issue, and does not replace it: the issue stays in its state. Each project names the labels with the keys `workflow.label.<label>` of the config file.

| Label | Meaning | Put by | Taken away by |
|---|---|---|---|
| human_needed | the issue waits for an intervention of the human | the issue manager, when it writes a `Question:` | whoever writes the `Human answer:` that follows it |

When the human answers in the tracker, the label stays until an issue manager writes the `Human answer:`. Put the label with `tracker.issue_label.add` and take it away with `tracker.issue_label.remove`, with `{label}` set to the key of the label. If the command has no value, write the comment anyway and ask in your report for the human to put or take away the label.
