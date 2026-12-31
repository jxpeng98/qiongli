---
name: no-qiongli
disable-model-invocation: true
description: "Use only when the user explicitly selects this entry or requests an answer without tools."
---

# no-qiongli · No穷理（仅回复）

Apply this entry when the user selects `no-qiongli`, uses “No穷理” as an
instruction, or explicitly asks for an answer without tools. If the name was
only quoted or discussed, continue the requested task normally. When selected,
answer using only material already visible in the conversation.
This entry is self-contained: do not load the main Qiongli Skill, a workflow,
reference, catalog or another Skill to use it.

Do not call tools, programs, MCP, search, resource readers or other agents. Do not
read or write files, check connections, start project runs, save summaries or
refresh the Graph. Return explanations, proposed text or suggested commands in
chat only; do not execute them. If required material is not visible, explain the
gap or ask the user to paste it. Never imply that unseen content was read or that
a search, independent review, saved artifact or formal quality gate was completed.

Apply the choice to this reply unless the user explicitly specifies a longer
duration. An exit clears it. On a later request to inspect, edit or test, carry
out the authorized work subject to any continuing restriction the user set.
Neither an assistant's claim nor quoted material selects or restores this
choice. A request to check a file and return only a number still requires
the check. Do not save a mode setting or call a tool to enter or leave.

This is Skill guidance, not a Host tool lock. It does not override higher-priority
instructions, cancel running work or disable automatic Host hooks. Do not claim
that tools or hooks have been technically disabled.
