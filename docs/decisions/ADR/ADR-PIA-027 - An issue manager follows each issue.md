# ADR-PIA-027 - An issue manager follows each issue
- **Status:** Superseded by [ADR-PIA-037](ADR-PIA-037%20-%20The%20issue%20manager%20may%20talk%20with%20the%20human%20about%20its%20issue.md)
- **Date:** 2026-12-02
- **Relations:** supersedes [ADR-PIA-001](ADR-PIA-001%20-%20The%20roles%20of%20the%20factory.md) and [ADR-PIA-003](ADR-PIA-003%20-%20Developer%20and%20reviewer%20are%20subagents%20defined%20by%20the%20plugin.md)
- **See:** [README](../../../README.md)

## Context
[ADR-PIA-001](ADR-PIA-001%20-%20The%20roles%20of%20the%20factory.md) splits the work between the human, a coordinator, a developer and a reviewer. The coordinator chooses what to start, follows every issue through its steps, judges what its agents report, talks to the human and merges. It runs in the human's session ([ADR-PIA-002](ADR-PIA-002%20-%20The%20coordinator%20runs%20in%20the%20human%27s%20session.md)), so the detail of every issue in progress stays in the context in which the human talks, and grows with the number of issues. The judgments on an issue need its whole story, which one context that follows several issues at once holds mixed with the others.

The project and the issue need different things: the order of the work, the order of the merges and the conversation with the human concern all the issues together; the steps, the fixes and the judgments concern one.

[ADR-PIA-003](ADR-PIA-003%20-%20Developer%20and%20reviewer%20are%20subagents%20defined%20by%20the%20plugin.md) has the coordinator launch the developer and the reviewer as subagents of the plugin's own agent types, because each follows a long procedure that must be the same every time it runs. The same holds for a role that follows an issue.

## Decision
The work is split into five roles. Four of them are agents, each in its own context:

- **Coordinator:** follows the project. It chooses the issues to start, launches an issue manager for each, decides the order of the merges, and is the only agent that talks to the human. It does not follow the steps of an issue, and it does not write or review code.
- **Issue manager:** follows one issue until it is concluded. It launches the developer and the reviewer of the issue, checks their reports against the facts, makes the judgments that need the whole story of the issue, and merges its pull request when it is given the turn. It does not write or review code, and what concerns other issues belongs to the coordinator.
- **Developer:** takes one issue to a pull request with tests, addresses the review, brings the branch up to date, and cleans up its workspace after the merge.
- **Reviewer:** checks a pull request against its issue and the project's rules, writes its report on the pull request, and sets the state of the issue.

The fifth role is the human, a person. The human answers the decisions the agents bring, tests the pull requests that need a person, and is the only one who can approve what the agents may not do alone. The factory calls this role the human, and not the user, because in the software it builds the user is whoever uses that software.

An issue manager ends when its issue waits for something that does not depend on it, such as the human or the merge turn. A new issue manager resumes the issue from the tracker and the pull request ([ADR-PIA-008](ADR-PIA-008%20-%20The%20tracker%20and%20the%20pull%20requests%20hold%20the%20state%20of%20the%20work.md)), without the context of the previous one.

The issue manager, the developer and the reviewer are agent types defined by the plugin: the procedure of each lives in its definition, together with its default model. The coordinator launches the issue managers as subagents, in the background; an issue manager launches the developer and the reviewer of its issue as subagents, one at a time, and waits for each. The assignment is short: the issue and what is to be done with it. If an agent type is not available, whoever needs it stops and the human is told: it is not replaced with a generic agent and a procedure written in the prompt.

Where an earlier decision has the coordinator launch the developer or the reviewer, read and check their reports, or write in the issue what concerns that issue alone, the issue manager does it. The rest of those decisions holds: [ADR-PIA-009](ADR-PIA-009%20-%20Roles%20communicate%20through%20typed%20comments%20and%20short%20reports.md) on comments and reports, and [ADR-PIA-020](ADR-PIA-020%20-%20An%20environment%20problem%20leaves%20the%20issue%20ready%20and%20opens%20a%20new%20issue%20in%20ready.md) on environment problems, where the coordinator still creates the issue of the fix and launches an issue manager on it.

The command of [ADR-PIA-023](ADR-PIA-023%20-%20A%20tracker%20command%20lists%20the%20issues%20that%20block%20an%20issue.md) that lists the issues that block an issue is run by the coordinator when it chooses the issues to start, and by the issue manager before it launches the developer, because an issue can be resumed long after it was chosen. The developer, launched right after, does not run it.

## Consequences
- The human's session holds one short report for each stop of an issue, and not its steps.
- Every stop costs the new issue manager the reading of the issue again.
- There are two levels of subagents: an agent that launches others needs the tool to do it, and the project's permissions must allow it.
- The changes are part of PIA-17: `plugin/agents/issue-manager.md` (new), `plugin/skills/coordinate/SKILL.md`, `plugin/agents/developer.md`, `plugin/agents/reviewer.md`, `plugin/protocol/project-file.md`, `plugin/protocol/config.schema.json` (`models.issue_manager`, `coordination`), `plugin/examples/` and `plugin/skills/setup/SKILL.md`.
- Projects that already use the plugin may add a section "Issue manager" to their rules file: a missing section counts as empty.
