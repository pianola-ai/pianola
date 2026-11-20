---
name: coordinate-issue
description: Starts the issue workflow for one issue by launching the coordinator agent. Use when the user asks to work on an issue.
argument-hint: "<issue-id>"
---

Launch the `issue-workflow:coordinator` agent with the Agent tool.

Pass only this prompt: `Coordinate issue $ARGUMENTS`.

When the agent returns, show its report to the user as is.
