# Diagrams
The diagrams of the factory, used to design it. Each one is a whiteboard on claude.ai; its source is saved here as a `.board.json` file, with the address of the whiteboard in its `whiteboard` field. The diagrams describe the factory as the code implements it, and are updated with the `diagram-keeper` skill of this repository.

## Notation
Every diagram uses the same two channels.

- **Colour = role:** grey or ink for the human, purple for the coordinator, green for the issue manager, blue for the developer, peach or terracotta for the reviewer. An arrow takes the colour of the role that acts.
- **Shape = implementation:** a person for the human, a rounded box for a skill, a hexagon for a subagent, a pill for a script or a project command, a section for the human's session, a document for a text the agents read, a database for the tracker, a cloud for the git host.

A dashed arrow is a final report, which wakes up the role that launched the agent. A legend is made of the marks it explains: a coloured arrow or line next to its name, never a sentence that describes the colour.

## Texts
Titles and subtitles follow the register of technical documentation. The title names the subject; the subtitle states the scope of the diagram ("States of an issue, allowed transitions and the role that makes each one"), never a sentence to remember, an antithesis or a rhythmic list. A note at the foot of a diagram names its sources.

## Catalog

| Diagram | File | Question it answers |
|---------|------|---------------------|
| [Layered architecture](https://claude.ai/artifact/DPMsLf54CYKLMHJZ9yo9Wt) | `layered-architecture.board.json` | Where does each part live? |
| [Roles and responsibilities](https://claude.ai/artifact/HnjLBCCAc6zabxBDCqttVp) | `roles-and-responsibilities.board.json` | What does each role do, and not do? |
| [Activation graph](https://claude.ai/artifact/P7DDy1eQv3aPQ4FuqjHBV6) | `activation-graph.board.json` | Who launches, loads or runs whom? |
| [Document dependencies](https://claude.ai/artifact/9R7ASu4aGJ89tVXVFun5hj) | `document-dependencies.board.json` | Which documents does each role read? |
| [Issue lifecycle](https://claude.ai/artifact/41q5yf1Y1aaLTmVeVSxt1Y) | `issue-lifecycle.board.json` | Which states can an issue be in, and who moves it? |
| [Issue sequence](https://claude.ai/artifact/97DeeFxvFLtL6CZcm7uV5o) | `issue-sequence.board.json` | What happens, in order, while one issue is worked on? |
| [Merge turn](https://claude.ai/artifact/RK62qdWzMkUrsGGjQ1npNL) | `merge-turn.board.json` | What happens between the assignment of the merge turn and the merge or the return of the turn? |
| [Workspace lifecycle](https://claude.ai/artifact/72FM1nxGQ4JhBQEgdvsqcC) | `workspace-lifecycle.board.json` | Who creates, keeps and removes each workspace? |
| [Human control points](https://claude.ai/artifact/7B7QeRoPhSk5m4DE47kLAd) | `human-control-points.board.json` | Where does the work wait for the human? |
| [Handling obstacles](https://claude.ai/artifact/SMCc9oK6c6S1HLQb8uQRH4) | `handling-obstacles.board.json` | What happens when the work cannot start? |
| [Communication matrix](https://claude.ai/artifact/Ha7nH9zgThpZxXZ78sxNMP) | `communication-matrix.board.json` | Which typed comments exist, who writes them and where? |

## Scope and sources of each diagram

### Layered architecture
- **Shows:** the plugin (one box per folder), the host project (`config.yaml` with its values and command families, `rules.md`) and the external systems, with four relations: the roles read the project files, the setup writes them, a profile gives the default of a missing key, the project commands reach the external systems.
- **Leaves out:** who launches whom, which file each role reads, the states.
- **Sources:** the folders of `plugin/`, `protocol/project-file.md`, `protocol/config.schema.json`.

### Roles and responsibilities
- **Shows:** a table with one column per role: implementation, what it does, what it must not do, the transitions it makes.
- **Leaves out:** the order of the work.
- **Sources:** ADR-PIA-027, `protocol/states.md`, `protocol/safety.md`, the agent definitions, `skills/coordinate/SKILL.md`.

### Activation graph
- **Shows:** the entities that run something (the human's session, the skills, the subagents, the plugin's scripts), the arrows "launches, loads or runs" with the assignment or condition of each, and the final reports of the issue managers, which wake the coordinator up.
- **Leaves out:** the project commands, which belong to the layered architecture; the reading of documents; states and comments.
- **Sources:** `skills/coordinate/SKILL.md` (the table of assignments and the start), `agents/issue-manager.md`, `skills/setup/SKILL.md`.

### Document dependencies
- **Shows:** a table with one row per document and one column per role, marking the documents each role's definition cites.
- **Leaves out:** the order in which they are read.
- **Sources:** the references to other documents in the agent definitions, in `skills/coordinate/SKILL.md` and in the protocol files.

### Issue lifecycle
- **Shows:** the states of an issue, the allowed transitions, the role that makes each one and the event that triggers it.
- **Leaves out:** the conditions that choose one transition over another, the distinction between normal and exceptional paths, the activities inside a state.
- **Sources:** `protocol/states.md`, ADR-PIA-030.

### Issue sequence
- **Shows:** the messages between human, coordinator, issue manager, developer, reviewer, tracker and git host for one issue: assignments, final reports, writes on the systems. The main path has one review round and one human test; each alternative path is a short scenario below it.
- **Leaves out:** the creation and removal of workspaces, the obstacle tree, the steps of the merge turn, which document each role reads.
- **Sources:** `skills/coordinate/SKILL.md`, the agent definitions, `protocol/comments.md`, `protocol/states.md`.

### Merge turn
- **Shows:** the steps of the issue manager while it has the merge turn, with the calls to `merge-turn.py` and their outcomes, the update of the branch with the developer and the reviewer, the returns to an earlier step and the reasons for which the turn is returned.
- **Leaves out:** the choice of the order and the coordinator's reaction to a returned turn; the steps after the merge, which are in the issue sequence; the inside of the script.
- **Sources:** `agents/issue-manager.md`, `protocol/reports.md`, ADR-PIA-031.

### Workspace lifecycle
- **Shows:** one lane per role and one column per state of the main path; a bar covers the states in which each workspace exists.
- **Leaves out:** the commands that create and remove them.
- **Sources:** ADR-PIA-011, ADR-PIA-021, ADR-PIA-028, the agent definitions.

### Human control points
- **Shows:** a table of the points where the work waits for the human, grouped by kind (approval, missing input, stuck work, notice), with who raises each and what the human does.
- **Leaves out:** the order in which they occur.
- **Sources:** `protocol/safety.md`, `protocol/risk.md`, the agent definitions, `skills/coordinate/SKILL.md`.

### Handling obstacles
- **Shows:** the decision tree when a developer cannot start the work, split by who can fix the problem.
- **Leaves out:** problems found after the work has started, named in a note.
- **Sources:** ADR-PIA-020, `agents/issue-manager.md`, `agents/developer.md`, `skills/coordinate/SKILL.md`.

### Communication matrix
- **Shows:** a table with one row per typed comment: author, where it is written, content.
- **Leaves out:** when each comment is written, which is in the issue sequence.
- **Sources:** `protocol/comments.md`.
