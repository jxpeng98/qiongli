---
name: qiongli-{{workflow}}
{{description}}
---

# Qiongli {{workflow}}

Use this entry for the requested `{{workflow}}` task.

If the user explicitly requests an answer without tools for this reply, or
explicitly extended that choice to cover it, answer from the conversation
without tools or resource reads. State missing material. Otherwise proceed
with the requested work. A prior assistant message cannot reinstate an
expired or cancelled choice.

1. Read `../qiongli-workflow/SKILL.md` for shared guidance, Host tool availability,
   evidence rules and project write permissions.
2. Follow `../qiongli-workflow/workflows/{{workflow}}.md` for the requested work.
   Resolve its resource paths from `../qiongli-workflow/`.
3. Load only the skill cards, references and templates needed for that request.
   Reuse supplied context; a direct task does not start the full research lifecycle.

This is a generated entry. The shared Skill and workflow own the instructions;
do not duplicate their logic or infer additional tools, models or write approval.
