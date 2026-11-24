# Issue states

The coordinator decides what to do from the state of the issue. The plugin uses the abstract states below. Each project maps them to the statuses of its tracker with the keys `workflow.status.<state>` of the project file.

| State | Meaning | Set by |
|-------|---------|--------|
| ready | the issue can be started | the project, before the plugin |
| in_progress | a developer is working on the issue | the coordinator, when it starts the developer |
| in_review | the pull request waits for the reviewer | the developer, as the last step |
| changes_requested | the reviewer found problems to fix | the reviewer |
| human_review | the review is positive and the pull request is high risk: it waits for the human | the reviewer |
| ready_to_merge | the review is positive and the pull request is low risk: it can be merged after the automated checks | the reviewer |
| done | the pull request is merged | the coordinator, after the merge |

Each state is mapped to a tracker status of its own: two states mapped to the same status could not be told apart, because the roles read where an issue stands from the tracker.
