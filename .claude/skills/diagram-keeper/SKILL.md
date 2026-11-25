---
name: diagram-keeper
description: Keeps the factory's diagrams under docs/diagrams aligned with the code. Use it after a change to the plugin (protocol, role definitions, skills, profiles, config schema) or to the decision register, when the user says "update the diagrams", "align the boards", "export the boards", "make a new diagram", or asks which diagrams a change touches. It updates the whiteboards on claude.ai and exports them to the repository. It does not decide the design: decision-writer and factory-architect do.
---

# Diagram keeper
The diagrams describe the factory as the code implements it. Their catalog, notation and text rules are in `docs/diagrams/README.md`: read it before anything else. Each diagram is a Whiteboard artifact on claude.ai, and its source is saved in `docs/diagrams/<name>.board.json`, whose `whiteboard` field holds the artifact's address.

## Which diagrams a change touches
For each file the change touched, find in the section "Scope and sources of each diagram" of the catalog the diagrams that list it among their sources. A decision of the register touches the diagrams that list its ADR, and those whose sources the decision changes.

Before you say what changes in a diagram, read the changed files and the current board: the change in each diagram is the difference between what the code says now and what the board shows now, not what the change's description suggests. Then list the touched diagrams to the user, with what changes in each, before you edit any board.

A change that adds a concept no diagram's scope covers (a new role, a new kind of workspace, a new external system) may need a new diagram: say so to the user, and do not stretch an existing diagram beyond its scope.

## Updating a board
1. Read the board's instructions with the Artifact tool (`action: "read"`, `type_url` of the Whiteboard type) if they are not in this conversation.
2. Read the whole board (`board/meta` and the collection `elements`) with ArtifactData: people edit the boards by hand, and the board, not the `.board.json` file, is the current version.
3. Change only the elements the change touches, with `update` and the `if_version` you read. Add new elements with new ids; remove an element together with its arrows. Never rebuild a board.
4. Keep the notation and the text rules of the catalog: colour = role, shape = implementation, legends made of marks, subtitle = scope.

## Making a new diagram
1. Agree with the user on its scope before drawing: what it shows, what it leaves out and which diagram covers what is left out. Write it as a new entry of the catalog, with its sources.
2. Choose the form from what it shows: a graph for relations, a table when the rows are many and independent, lanes for time.
3. Create the board from the Whiteboard type, with the title and a subtitle that states the scope, and a note at its foot that names the sources.
4. Add its row to the catalog table.

## Exporting
After every change to a board, export it: for each board, `list` the collection `elements` (`query.limit` 1000) and `get` `board/meta` with ArtifactData into a temporary folder, then write `docs/diagrams/<name>.board.json` as one JSON object with the fields `whiteboard` (the artifact's address), `board.meta` and `elements` (each element by id, ordered by the number in its id). The file name is the board's title in lowercase, words joined by hyphens.

## What not to do
- Do not draw what the code does not do yet: a diagram changes after the implementation, not with the decision.
- Do not write sentences to remember in titles, subtitles or legends.
- Do not leave a board and its `.board.json` out of step at the end of the work.
