---
description: Qiongli unified research workflow entrypoint for Claude Desktop, Claude Code, and plugin installs.
---

# Qiongli

$ARGUMENTS

Honor reply-only (no-qiongli / NoQ问理 / 仅回复 / 不处理 / no 处理 / no tools)
first. Answer from the conversation without tools, resource reads, agents or
files. State missing material. Keep this choice until explicit resumption
unless limited to one reply.

Otherwise use the package root `SKILL.md` once. Preserve the original request
and follow its Route by intent table or `references/task-routes.md` for a known
ID. Do not re-enter this router.
