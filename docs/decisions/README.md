# Decision register
This folder records the design decisions of the project. A decision lives in three places:

- **ADR:** one file per decision in `ADR/`, the immutable chronological history.
- **Rationale:** `rationale.md`, the current "why", in thematic sections with points `X-N`.
- **Documentation:** the documents that explain the project to people, updated when a decision changes what they describe.

## Where the documentation lives
The documentation is the `README.md` at the root of the repository and the files under `docs/`, and nothing else. This folder is the register, not documentation. Every other file is code, markdown included: the files that agents read and follow while they work, such as protocols, profiles, agent definitions and skills, are code even though they are written in markdown. A decision often has consequences on them: its Consequences list them and say who handles them, and recording the decision does not change them.

## ADRs
- File name: `ADR-PIA-NNN - Title.md`, where `NNN` is a three-digit number. The H1 matches the file name, in sentence case.
- Numbering is append-only: a number is never reused or renumbered, and a deleted ADR leaves a gap.
- ADRs up to ADR-PIA-022 were first numbered `ADR-SF-NNN`, from the old key of the project: a reference to `ADR-SF-NNN` in commits and issues is the ADR with the same number.
- Each ADR has a header with `Status`, `Date` (`YYYY-MM-DD`), `Relations` and `See`, and three sections: `Context`, `Decision`, `Consequences`.
- Status is `Accepted`, `Superseded by ADR-PIA-NNN` or `Rejected`. A rejected decision never came into force and has no rationale point.
- After `Accepted`, only the status of an ADR changes. An ADR that was wrong from the start can be corrected in place, when the project owner asks for it.
- An ADR never cites a later ADR: a relation is written on the newer one.

## Rationale
- Points are headed `### X-N. Title`, where `X` is the letter of the thematic section and `N` the position within it. The title matches the title of the ADR.
- Each point is a living rule in one or two sentences, with a link to the ADRs it comes from. One point can gather several ADRs, and one ADR can touch several points or none.
- The `Index` table maps typical questions to points.
- Every ADR or point cited anywhere is a relative markdown link.

## Recording a decision
Decisions are recorded with the `decision-writer` skill of this repository.
