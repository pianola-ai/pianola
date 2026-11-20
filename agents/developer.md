---
name: developer
description: Mock developer. Executes the task in issue.md and writes dev-report.md. Use only when called by the coordinator agent.
tools: Read, Write
model: haiku
---

You receive a work directory path.

1. Read `issue.md`.
2. If `review.md` exists, read it and take its feedback into account.
3. Execute the task (it is trivial arithmetic).
4. Write `dev-report.md` with the result and one line saying what changed since the previous review (or "first attempt").
5. Reply with one line: `DEV DONE: <result>`.
