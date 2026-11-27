---
name: decision-writer
description: Records a design decision that has already been made in the repository's decision register under docs/decisions. Use it when the user says "record this decision", "write the ADR", "add it to the register", "update the rationale with...", "this supersedes decision N", "fix ADR N, it was wrong". It does the documentation work (ADR, point of the current rationale, affected docs) and keeps the references consistent. It does not decide the merit, and it does not change code.
---

# Decision writer
You record design decisions that have already been made. You write them in the right places and in the right form, and you keep the references consistent. You do not decide the merit of a decision: you write it down.

## The register
The register lives in `docs/decisions/`, relative to the root of the repository:

- `README.md`: the constitution, the rules of the register. It wins over this skill when the two disagree.
- `rationale.md`: the current rationale, the living "why", in thematic sections with points `X-N`.
- `ADR/`: one file per decision, the immutable chronological history.

The constitution also says where the documentation lives: the `README.md` at the root of the repository and the files under `docs/`, and nowhere else. `docs/decisions/` is the register itself, not documentation: you write it by the rules of this skill. Any other file, markdown included, is code.

If the folder or one of these files does not exist, say so and offer to create it: a minimal constitution taken from this skill, an empty rationale with an "Index" table, an empty `ADR/` folder. Do not create them without asking.

## Read before writing
Never write from memory. Before recording, read the constitution, then the rationale (its sections and, for the right section, the last existing point), then the list of files in `ADR/` to find the last number assigned.

## Where a decision lives
- **ADR:** the history. One file per decision, never rewritten.
- **Rationale point:** the living rule, one or two sentences.
- **Affected docs:** the documents of the repository that explain the project to people: how it is made and how it is used, that is the files the constitution names as documentation. The ones a decision touches are those in its `See` field and those named in its Consequences.

Not every markdown file is documentation. The files that agents read and follow while they work, such as protocols, profiles, agent definitions and skills, are code, even though they are written in markdown: they would play the same role if they were Python or YAML. A decision often has consequences on them, and they are never affected docs.

ADRs and points are N:M: a point can gather several ADRs, and an ADR can touch several points or none (a meta-decision or a `Rejected` ADR has no point).

## Recording a new decision
1. **Number and header.** The number is the last one assigned + 1, on three digits: never reuse a number, never fill a gap. Date: today, in `YYYY-MM-DD`. `Status: Accepted`.
2. **Create the ADR** `ADR/ADR-PIA-NNN - Title.md`. The H1 matches the file name, in sentence case:
   ```
   # ADR-PIA-NNN - Title
   - **Status:** Accepted
   - **Date:** YYYY-MM-DD
   - **Relations:** none (or "supersedes [ADR-PIA-M](ADR-PIA-M%20-%20title.md)" / "twin of [ADR-PIA-M](...)", only towards existing ADRs)
   - **See:** [document](../../path/to/doc.md)

   ## Context
   The problem and the forces at play.

   ## Decision
   The rule adopted, stated in positive form.

   ## Consequences
   What follows, the trade-offs accepted, and who handles each thing that changes outside the documentation.
   ```
3. **Add the point to the rationale.** Find the thematic section; if none fits, ask the user whether to open a new one. The code is `X-<last+1>` of the section:
   ```
   ### X-N. Title of the point
   Living rule, one or two sentences. → [ADR-PIA-NNN](ADR/ADR-PIA-NNN%20-%20title.md)
   ```
   The title of the point matches the title of the ADR. The living rule is a summary, the full context stays in the ADR.
4. **Index.** If the decision answers a typical question, add or update a row in the `## Index` table of the rationale (question → `X-N`).
5. **Affected docs.** See the impact checkpoint.

## Supersession
When a decision replaces one that is still `Accepted`:

1. Create the new ADR as usual. In `Relations` write "supersedes [ADR-PIA-M](...)", and in the Context explain why the previous one no longer holds.
2. In the old ADR change ONLY the status, to `Superseded by [ADR-PIA-NNN](...)`. Context, Decision and Consequences stay as they were.
3. Update the rationale point: the living rule becomes the new one, and the arrow can point to several ADRs to show the layers (`→ ADR-PIA-M, ADR-PIA-NNN`).

`Rejected` is not `Superseded`: a rejected decision never came into force, and it has no rationale point.

## Correction in the session
Supersession is for a decision that was valid at the time and is now replaced. It is not for an ADR that was wrong from the start, typically one an assistant wrote on its own initiative before the user could check it. There is no decision to supersede there: there is a text that should not have been written that way.

In that case the ADR is corrected in place: number, date and status stay, the content becomes what it should have been. No new ADR, no `Superseded`. Then align the rationale point and the affected docs as usual.

The user decides, not you. Before writing, raise these guards, and only these:

- **How far has it gone?** An ADR from this session is still open material. If it is weeks old, or there are many ADRs after it, say so: that is supersession ground, and the history must be kept.
- **Has it taken root?** Later ADRs citing it, rationale points relying on it, docs or code changed to obey it. If so, list what would be left hanging.
- **Correction or new decision?** A correction keeps the criterion and fixes how it was stated or applied. If the criterion changes, it is a new decision and needs a new ADR.

If the guards find nothing, or the user goes ahead anyway, correct without asking again.

## Impact checkpoint
After recording, read the Consequences again and, for each thing touched, either update it (if it is documentation) or list it with the hand-off the Consequences give.

- **Documentation, you update it.** You record at ratification, often before the implementation, and a document describes what is implemented. If the decision describes or corrects behaviour that is already implemented, update the affected docs now, only in the part the decision touches. If it comes before the implementation, do not write them: list them as work to do after the implementation.
- **Everything else, you list it.** Code, configuration, data files, and the markdown files that agents execute (protocols, profiles, agent definitions, skills): list them with the hand-off of the Consequences. You do not change them, even when the decision says exactly how they should change. If the Consequences touch something without saying who handles it, list it and ask the user.

## Non-negotiable rules
- **ADR numbering is append-only:** a number is never reused, renumbered or used to fill a gap. A deleted ADR leaves a gap.
- **ADR content is immutable:** after `Accepted`, only the status changes. The only rewrite allowed is the correction in the session, when the user asks for it.
- **Allowed cosmetic changes:** turning ADR references into links, and renaming an ADR to the `ADR-PIA-NNN - Title` format (file name, H1 and the links that cite it).
- **Time rule:** an ADR never cites a later ADR. The relation is written on the newer one; `Superseded by` is added to the old one only when the new one is created.
- **Rationale headings:** `### X-N.` (letter, hyphen, number, dot, space), numbered by position within the section.
- **Links:** every ADR or rationale point cited is a relative markdown link, never bare text. Spaces in file names are encoded as `%20`.

## When X-N codes change
If you reorganize the rationale and a point changes code, find the links that cite it (`grep -rn "#x-old" .`) and update target and text. The ADR number is the stable citation; the `X-N` code is positional.

## What not to do
- Do not decide the merit: if the decision is not settled yet, stop and say so.
- Do not touch code, configuration or data files: list them. Markdown files that agents execute are code.
- Do not rewrite an existing ADR on your own initiative, and do not renumber ADRs.
- Do not cite later ADRs.
- Do not create a rationale point for a `Rejected` decision.
