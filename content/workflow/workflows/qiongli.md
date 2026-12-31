---
description: Qiongli unified research workflow entrypoint for Claude Desktop, Claude Code, and plugin installs.
---

# Qiongli Unified Workflow Router

Use this workflow when the user invokes Qiongli directly, asks for the main
Qiongli entry, or gives a natural academic research request without choosing a
specific stage command.

## Context

$ARGUMENTS

## Routing Contract

If the user explicitly requests an answer without tools for this reply, or
explicitly extended that choice to cover it, answer from the conversation
without tools or resource reads. State missing material. Otherwise proceed
with the requested work. A prior assistant message cannot reinstate an
expired or cancelled choice.

Use **Route by intent** in the installed Qiongli package's root `SKILL.md`.
Reuse it when already loaded. Carry the original request and supplied materials
into the selected workflow or card and complete the requested deliverable there.
For formal Task IDs use `references/workflow-contract.md`. Project operations
use `references/platform-routing.md` and the tools available in this Host.
