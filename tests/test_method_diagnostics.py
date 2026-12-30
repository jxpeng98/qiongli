from __future__ import annotations

import tempfile
import textwrap
import unittest
from pathlib import Path

from qiongli.source_layout import RepoLayout
from scripts.audit_method_diagnostics import audit_method_diagnostic_report


REPO_ROOT = Path(__file__).resolve().parents[1]


class MethodDiagnosticsTests(unittest.TestCase):
    def test_stage_c_skills_reference_method_diagnostics(self) -> None:
        for relative in (
            "skills/C_design/study-designer.md",
            "skills/C_design/robustness-planner.md",
            "skills/C_design/variable-operationalizer.md",
        ):
            card = RepoLayout(REPO_ROOT).resolve_source_path(relative).read_text()
            self.assertIn("`references/stage-C-design.md`", card, relative)
        guide = RepoLayout(REPO_ROOT).workflow / "references/stage-C-design.md"
        diagnostics = guide.read_text().split("## Method diagnostics", 1)[1].split("\n## ", 1)[0]
        name = "method-diagnostic-report.md"
        self.assertIn(f"templates/{name}", diagnostics)
        form = (RepoLayout(REPO_ROOT).templates / name).read_text()
        for path in ("design/method-diagnostic-report.md", "design/validity-threat-matrix.md"):
            self.assertIn(path, diagnostics)
            self.assertIn(path, form)
        matrix, plan = form.split("# Robustness / Sensitivity Plan")
        for category in ("construct validity", "measurement validity", "internal validity",
                         "external validity", "statistical conclusion validity", "missingness",
                         "confounding", "selection bias", "data leakage"):
            self.assertIn(f"| {category} |", matrix)
        self.assertIn("design/robustness_plan.md", plan)
        self.assertIn("| # | Threat | Check | Changes | Pass/Fail Criterion | Priority |", plan)
        checks = (guide.parent / "methods/design-checks.md").read_text()
        self.assertIn(f"templates/{name}", checks)
        self.assertNotIn("Pass/Fail Criterion", checks)

    def test_complete_method_diagnostic_report_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            report_path = Path(tmp_dir) / "method-diagnostic-report.md"
            report_path.write_text(
                textwrap.dedent(
                    """\
                    # Method Diagnostic Report

                    ## Design Summary
                    Summary.

                    ## Validity Threat Matrix
                    | Threat | Risk | Mitigation |
                    |---|---|---|
                    | construct validity | medium | triangulate measures |

                    ## Method-Specific Checks
                    Checks.

                    ## Insufficient Input Notes
                    None.
                    """
                ),
                encoding="utf-8",
            )

            result = audit_method_diagnostic_report(report_path)

        self.assertEqual([], result.errors)


if __name__ == "__main__":
    unittest.main()
