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

## To test

The comment starts with `[Developer] To test:` followed by the issue reference and the pull request, for example `[Developer] To test: XXX-24, PR #109`. Then, in this order:

- **Before starting:** data or commands to prepare (for example creating an administrator with a console command). Only if needed.
- **Numbered steps:** for each step, where to go (a route or a screen), what to do, which values to enter and what must be seen.
- **Negative cases:** from one to three (wrong data, access denied, and the like), each with what must be seen.
- **Effects to check:** where to look for the consequences (for example the emails sent, an administrator page).
- **What cannot be tried yet:** and why (for example features that arrive with other issues).

When a later change alters the steps, a new `To test:` comment is written. The latest one counts.

<!-- reviewer and orchestrator rows: added when those agents are discussed -->
