from __future__ import annotations

import subprocess
import tempfile
import textwrap
import unittest
from pathlib import Path

from scripts.audit_skill_sections import REQUIRED_SECTIONS, audit_skills, extract_skill_sections, render_markdown_report

from tests._isolation import isolate as setUpModule


class AuditSkillSectionsTests(unittest.TestCase):
    def test_section_coverage_accepts_case_and_canonical_failure_modes(self) -> None:
        content = '---\nfailure_modes:\n  - "Inventing a causal explanation"\n---\n\n## quality bar\n\nCheck evidence.\n'
        self.assertEqual(extract_skill_sections(content), {"quality bar", "common pitfalls"})
        self.assertNotIn("purpose", extract_skill_sections("Purpose appears only in prose."))

    def test_empty_malformed_or_body_failure_modes_do_not_supply_pitfalls(self) -> None:
        for value in ('[]', '[""]', '[null]', '"placeholder"', '[unterminated'):
            with self.subTest(value=value):
                self.assertNotIn("common pitfalls", extract_skill_sections(f'---\nfailure_modes: {value}\n---\n'))
        self.assertNotIn("common pitfalls", extract_skill_sections('failure_modes:\n  - body text\n'))
    def test_stage_relation_includes_coursework_and_dissertation(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            card = self._write_skill(root, "skills/L_coursework/check.md", "L5")
            for task in ("L5", "M7", "C3_5", "Z9"):
                card.write_text(f"Check {task} against the supplied evidence.")
                missing = audit_skills(root).skill_results[0].missing_constraints
                self.assertEqual("task-stage relation" in missing, task == "Z9", task)

    def test_shared_rubric_requires_an_explicit_instruction_and_actual_rules(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            name = "references/academic-output-rubric.md"
            card = self._write_skill(root, "skills/A_framing/check.md", f"Apply `{name}`.")
            rules = {"insufficient-input behavior", "claim strength rules", "no hallucinated citations/data"}

            def missing():
                return set(audit_skills(root).skill_results[0].missing_constraints)

            self.assertLessEqual(rules, missing())
            rubric = self._write_skill(root, f"qiongli-workflow/{name}", "Never invent evidence.")
            self.assertIn("claim strength rules", missing())
            self.assertIn("insufficient-input behavior", missing())
            rubric.write_text("Never invent evidence. Mark missing inputs. Separate finding, "
                              "interpretation and implication. A1 `example.md`.")
            self.assertFalse(rules & missing())
            self.assertLessEqual({"evidence handling", "task-stage relation", "canonical artifact path"}, missing())
            card.write_text(f"See `{name}`.")
            self.assertLessEqual(rules, missing())

    def _write_skill(self, root: Path, rel: str, body: str) -> Path:
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(textwrap.dedent(body).strip() + "\n", encoding="utf-8")
        return path

    def test_audit_reports_required_section_and_constraint_coverage(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            self._write_skill(
                root,
                "skills/A_framing/demo-skill.md",
                """\
                ---
                id: demo-skill
                stage: A_framing
                outputs:
                  - artifact: "framing/demo.md"
                ---

                # Demo Skill

                ## Purpose

                Refine a research question.

                ## Inputs

                Use `RESEARCH/[topic]/framing/research_question.md`; if inputs are missing, write a gap note.

                ## Process

                1. Separate finding, interpretation, and implication.
                2. Bind every claim to evidence.

                ## Output Contract

                Write `RESEARCH/[topic]/framing/demo.md`.

                ## Quality Bar

                - Do not invent citations, data, or statistical results.

                ## Common Pitfalls

                - Avoid platform-specific instructions.
                """,
            )

            result = audit_skills(root)

        self.assertEqual(result.total_skills, 1)
        self.assertEqual(result.section_coverage["Purpose"].present, 1)
        self.assertTrue(result.skill_results[0].is_complete)
        self.assertEqual(result.skill_results[0].missing_sections, [])
        self.assertEqual(result.skill_results[0].missing_constraints, [])

    def test_audit_prioritizes_core_stage_skill_with_missing_contract(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            self._write_skill(
                root,
                "skills/F_writing/weak-skill.md",
                """\
                ---
                id: weak-skill
                stage: F_writing
                ---

                # Weak Skill

                ## Purpose

                Improve writing.
                """,
            )

            result = audit_skills(root)
            report = render_markdown_report(result)

        weak = result.skill_results[0]
        self.assertEqual(set(weak.missing_sections), set(REQUIRED_SECTIONS) - {"Purpose"})
        self.assertIn("F_writing", result.stage_coverage)
        self.assertIn("weak-skill.md", report)
        self.assertIn("First Batch Priority", report)

    def test_cli_writes_report_and_strict_fails_when_gaps_exist(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            report_path = root / "report.md"
            self._write_skill(
                root,
                "skills/B_literature/weak-skill.md",
                """\
                ---
                id: weak-skill
                stage: B_literature
                ---

                # Weak Skill

                ## Purpose

                Search literature.
                """,
            )

            result = subprocess.run(
                [
                    "python3",
                    str(Path(__file__).resolve().parents[1] / "scripts" / "audit_skill_sections.py"),
                    "--root",
                    str(root),
                    "--output",
                    str(report_path),
                    "--strict",
                ],
                text=True,
                capture_output=True,
                check=False,
            )

            self.assertEqual(result.returncode, 1)
            self.assertTrue(report_path.is_file())
            self.assertIn("missing required skill quality coverage", result.stderr)


if __name__ == "__main__":
    unittest.main()
