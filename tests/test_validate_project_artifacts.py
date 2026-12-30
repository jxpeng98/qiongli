from __future__ import annotations

import contextlib
import io
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import yaml

from tooling.scripts import validate_project_artifacts


REPO_ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = REPO_ROOT / "scripts" / "validate_project_artifacts.py"


class ValidateProjectArtifactsTests(unittest.TestCase):
    def test_every_task_retains_its_outputs_and_prerequisites(self) -> None:
        source = validate_project_artifacts.read_contract(REPO_ROOT)
        contract = yaml.safe_load(source)
        for task, entry in contract["task_catalog"].items():
            with self.subTest(task=task):
                plan = validate_project_artifacts.build_task_plan(source, task)
                self.assertEqual(validate_project_artifacts.load_task_outputs(source, task), entry["outputs"])
                ordered = plan["requires_all_order"]
                self.assertEqual(ordered[-1], task)
                alternatives = []
                for i, node in enumerate(ordered):
                    deps = contract["dependency_catalog"][node]
                    self.assertLessEqual(set(deps.get("prerequisites_all", [])), set(ordered[:i]))
                    if "prerequisites_any" in deps:
                        alternatives.append({"task": node, "any_of": deps["prerequisites_any"]})
                self.assertEqual(plan["any_of_requirements"], alternatives)

    def test_shared_output_index_preserves_every_task_binding(self):
        source = validate_project_artifacts.read_contract(REPO_ROOT)
        catalog = yaml.safe_load(source)["task_catalog"]
        owners = validate_project_artifacts.output_owners(source, catalog)
        self.assertEqual(len(owners), 118)
        self.assertEqual(sum(len(ids) > 1 for ids in owners.values()), 13)
        self.assertEqual(sum(map(len, owners.values())), 136)
        self.assertEqual(owners["analysis/"], ["I1", "I2", "I3", "I7"])
        self.assertEqual(owners["manuscript/manuscript.md"], ["B4", "D2", "F2", "F3"])
        for task, entry in catalog.items():
            self.assertCountEqual([path for path, ids in owners.items() if task in ids], entry["outputs"])

    def test_repeated_cli_tasks_share_checks_but_keep_each_deck(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "RESEARCH/example/presentation"
            root.mkdir(parents=True)
            (root / "slides.bib").write_text("example")
            (root / "slidev").mkdir()
            (root / "slidev/slides.md").write_text("# Slides")
            run = subprocess.run(
                [sys.executable, str(MODULE_PATH), "--cwd", tmp, "--topic", "example",
                 "--task-id", "K3", "--task-id", "k4", "--task-id", "K3"],
                text=True, capture_output=True,
            )
            self.assertEqual(run.returncode, 1)
            self.assertEqual(run.stdout.count("output file exists: presentation/slides.bib"), 1)
            self.assertIn("K3, K4 output file exists: presentation/slides.bib", run.stdout)
            self.assertIn("K4 missing output dir: presentation/beamer/", run.stdout)
            self.assertIn("K1 prerequisites_any missing", run.stdout)

    def test_shared_paths_do_not_skip_task_checks_or_mask_empty_artifacts(self):
        source = validate_project_artifacts.read_contract(REPO_ROOT)
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()):
            root = Path(tmp)
            (root / "design").mkdir()
            (root / "design/method-diagnostic-report.md").write_text("  ")
            report = validate_project_artifacts.ValidationReport()
            with patch.object(validate_project_artifacts, "validate_literature_stage_quality") as check:
                validate_project_artifacts.validate_task_outputs(source, root, ["C3_5", "C1"], report)
            self.assertEqual([c.args[1] for c in check.call_args_list], ["A1", "C1", "C3", "C3_5"])
            self.assertEqual([w for w in report.warnings if "method-diagnostic-report.md" in w],
                             ["C1, C3_5 output file appears empty: design/method-diagnostic-report.md"])
            self.assertTrue(any("Recommended prerequisite incomplete: A1_5" in w for w in report.warnings))
            self.assertEqual(sum("design/validity-threat-matrix.md" in msg for msg in report.errors), 1)
            self.assertIn("C3_5 missing output file: design/robustness_plan.md", report.errors)
            self.assertEqual(validate_project_artifacts.finalize(report, True, False), 1)

    def test_strict_mode_blocks_a_single_empty_shared_file_without_other_errors(self):
        source = validate_project_artifacts.read_contract(REPO_ROOT)
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()):
            root = Path(tmp)
            for path in validate_project_artifacts.output_owners(source, ["A1", "C1", "C3", "C3_5"]):
                target = root / path
                target.parent.mkdir(exist_ok=True)
                target.write_text(" " if path == "design/validity-threat-matrix.md" else "example")
            report = validate_project_artifacts.ValidationReport()
            validate_project_artifacts.validate_task_outputs(source, root, "C3_5", report)
            self.assertFalse(report.errors)
            self.assertEqual(report.warnings, [
                "C1, C3_5 output file appears empty: design/validity-threat-matrix.md"
            ])
            self.assertEqual(validate_project_artifacts.finalize(report, False, False), 0)
            self.assertEqual(validate_project_artifacts.finalize(report, True, False), 1)

    def test_reject_unknown_tasks_and_dependencies(self) -> None:
        source = validate_project_artifacts.read_contract(REPO_ROOT)
        for task in ("Z9", "L8", "M7_5", "C3_", "C3__5"):
            with self.subTest(task=task), self.assertRaises(ValueError):
                validate_project_artifacts.build_task_plan(source, task)
        for task, prerequisite in (("L5", "L3"), ("M7", "M6")):
            damaged = source.replace(f'      - "{prerequisite}"', '      - "Z9"')
            with self.subTest(task=task), self.assertRaisesRegex(ValueError, "Z9"):
                validate_project_artifacts.build_task_plan(damaged, task)

    def test_reject_cycle_in_dissertation_prerequisites(self) -> None:
        source = validate_project_artifacts.read_contract(REPO_ROOT)
        damaged = source.replace('      - "M6"', '      - "M7"')
        with self.assertRaisesRegex(ValueError, "Cycle detected"):
            validate_project_artifacts.build_task_plan(damaged, "M7")

    def test_coursework_alternatives_and_dissertation_chain_on_disk(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "RESEARCH" / "example"

            def write(*names):
                for name in names:
                    path = root / name
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_text("example", encoding="utf-8")

            def validate(task, expected):
                result = subprocess.run(
                    [sys.executable, str(MODULE_PATH), "--cwd", tmp, "--topic", "example",
                     "--task-id", task, "--strict"], text=True, capture_output=True,
                )
                self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
                self.assertNotIn("Traceback", result.stderr)
                return result.stdout

            write("coursework/draft.md", "dissertation/defense_prep.md")
            self.assertIn("L5 prerequisites_any missing", validate("L5", 1))
            (root / "coursework/claim_evidence_plan.md").mkdir()
            write("coursework/citation_plan.md")
            self.assertIn("L5 prerequisites_any missing", validate("L5", 1))
            write("coursework/outline.md")
            validate("L5", 0)
            self.assertIn("M6 missing output", validate("M7", 1))
            write("dissertation/dissertation_plan.md", "dissertation/chapter_map.md",
                  "dissertation/final_readiness.md")
            validate("M7", 0)
            self.assertIn("Task ID not found", validate("L8", 1))

    def test_build_task_plan_supports_j_and_k_tasks_from_contract(self) -> None:
        contract = validate_project_artifacts.read_contract(REPO_ROOT)

        j_plan = validate_project_artifacts.build_task_plan(contract, "J1")
        k_plan = validate_project_artifacts.build_task_plan(contract, "K1")

        self.assertEqual(j_plan["task_id"], "J1")
        self.assertTrue(j_plan["requires_all_order"])
        self.assertEqual(k_plan["task_id"], "K1")
        self.assertTrue(k_plan["requires_all_order"])


if __name__ == "__main__":
    unittest.main()
