from __future__ import annotations

import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import yaml


REPO_ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = REPO_ROOT / "scripts" / "validate_project_artifacts.py"

spec = importlib.util.spec_from_file_location("validate_project_artifacts", MODULE_PATH)
assert spec is not None and spec.loader is not None
validate_project_artifacts = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = validate_project_artifacts
spec.loader.exec_module(validate_project_artifacts)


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
