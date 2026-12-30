from __future__ import annotations

import json
import re
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import yaml

from tooling.scripts.audit_skill_resource_links import audit_package_resource_links
from tooling.scripts import materialize_subject_package as distribution

# Exercise the same distribution entry point as scripts/materialize_subject_package.py.
from tooling.scripts.materialize_subject_package import (
    MaterializeOptions,
    SubjectMaterializationError,
    materialize_subject_package,
)


REPO_ROOT = Path(__file__).resolve().parents[1]


class SubjectMaterializerTests(unittest.TestCase):
    def test_core_skill_entrypoint_keeps_codex_discovery_keywords_and_workflows(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            out = Path(tmp_dir) / "qiongli-workflow"

            materialize_subject_package(
                MaterializeOptions(
                    source=REPO_ROOT,
                    out=out,
                    subject="core",
                    flavor="full",
                    coverage="complete",
                )
            )

            skill_text = (out / "SKILL.md").read_text(encoding="utf-8")
            frontmatter = skill_text.split("---", 2)[1]
            skill_metadata = yaml.safe_load(frontmatter)

            self.assertIn("literature review", skill_metadata["description"])
            self.assertIn("manuscript writing", skill_metadata["description"])
            self.assertIn("Cross-Platform Trigger Contract", skill_text)
            self.assertIn("Workflow Entry Points", skill_text)
            self.assertIn("/lit-review", skill_text)
            self.assertIn("/academic-write", skill_text)

    def test_core_skill_entrypoint_explains_runtime_subject_refinement(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            out = Path(tmp_dir) / "qiongli-workflow"

            materialize_subject_package(
                MaterializeOptions(source=REPO_ROOT, out=out, subject="core", flavor="full")
            )

            text = (out / "SKILL.md").read_text(encoding="utf-8")

        self.assertIn("## Runtime Subject Refinement", text)
        self.assertIn("borrowed method lens", text)
        self.assertIn("Do not switch the whole project subject from a single method signal.", text)

    def test_core_full_package_contains_adaptive_subject_resources(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            out = Path(tmp_dir) / "qiongli-workflow"

            materialize_subject_package(
                MaterializeOptions(
                    source=REPO_ROOT,
                    out=out,
                    subject="core",
                    flavor="full",
                    coverage="complete",
                )
            )

            manifest = json.loads((out / "SUBJECT_MANIFEST.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["subject"], "core")
            self.assertIn("adaptive_subject_refinement", manifest)
            self.assertTrue(manifest["adaptive_subject_refinement"]["enabled"])
            self.assertEqual(
                manifest["adaptive_subject_refinement"]["contract"],
                "standards/subject-refinement-contract.yaml",
            )
            self.assertTrue((out / "standards" / "subject-refinement-contract.yaml").exists())
            self.assertTrue((out / "subjects" / "catalog.yaml").exists())
            self.assertTrue((out / "subjects" / "finance" / "skills" / "finance-identification-risk-auditor.md").exists())
            self.assertTrue((out / "subjects" / "economics" / "skills" / "econ-identification-auditor.md").exists())

    def test_core_desktop_package_contains_compact_refinement_index_under_budget(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            out = Path(tmp_dir) / "qiongli"

            materialize_subject_package(
                MaterializeOptions(source=REPO_ROOT, out=out, subject="core", flavor="desktop")
            )

            files = [path for path in out.rglob("*") if path.is_file()]
            self.assertLessEqual(len(files), 180)
            self.assertTrue((out / "standards" / "subject-refinement-contract.yaml").exists())
            self.assertTrue((out / "subjects" / "refinement-index.yaml").exists())
            self.assertFalse((out / "subjects" / "finance" / "skills" / "finance-identification-risk-auditor.md").exists())

    def test_non_core_desktop_packages_omit_adaptive_resources_under_file_budget(self) -> None:
        for subject in ("business", "economics"):
            with self.subTest(subject=subject), tempfile.TemporaryDirectory() as tmp_dir:
                out = Path(tmp_dir) / "qiongli"

                materialize_subject_package(
                    MaterializeOptions(
                        source=REPO_ROOT,
                        out=out,
                        subject=subject,
                        flavor="desktop",
                        coverage="focused",
                    )
                )

                files = [path for path in out.rglob("*") if path.is_file()]
                manifest = json.loads((out / "SUBJECT_MANIFEST.json").read_text(encoding="utf-8"))
                refinement = manifest["adaptive_subject_refinement"]

                self.assertLessEqual(len(files), 180)
                self.assertFalse(refinement["enabled"])
                self.assertNotIn("resource_index", refinement)
                self.assertFalse((out / "subjects" / "catalog.yaml").exists())
                self.assertFalse((out / "subjects" / "refinement-index.yaml").exists())

    def test_non_core_full_package_disables_adaptive_refinement_without_resource_index(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            out = Path(tmp_dir) / "qiongli-workflow"

            materialize_subject_package(
                MaterializeOptions(
                    source=REPO_ROOT,
                    out=out,
                    subject="economics",
                    flavor="full",
                    coverage="focused",
                )
            )

            manifest = json.loads((out / "SUBJECT_MANIFEST.json").read_text(encoding="utf-8"))
            refinement = manifest["adaptive_subject_refinement"]

            self.assertFalse(refinement["enabled"])
            self.assertNotIn("resource_index", refinement)
            self.assertFalse((out / "subjects" / "catalog.yaml").exists())

    def test_non_core_materialization_ignores_payload_like_subject_tree(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            workflow = root / "qiongli-workflow"
            (workflow / "skills" / "I_code").mkdir(parents=True)
            (workflow / "references").mkdir()
            (workflow / "references/workflow-contract.md").write_text("# Contract\n", encoding="utf-8")
            (workflow / "VERSION").write_text("v9.9.9\n", encoding="utf-8")
            (workflow / "SKILL.md").write_text("---\nname: qiongli\n---\n", encoding="utf-8")
            (workflow / "skills-core.md").write_text("# Core\n", encoding="utf-8")
            (workflow / "skills-summary.md").write_text("# Summary\n", encoding="utf-8")
            (workflow / "skills" / "I_code" / "stats-engine.md").write_text(
                "# Stats Engine\n\nCore stats guidance.\n",
                encoding="utf-8",
            )
            (root / "skills").mkdir()
            (root / "skills" / "registry.yaml").write_text(
                "\n".join(
                    [
                        "skills:",
                        "  - id: stats-engine",
                        "    stage: I_code",
                        "    version: \"9.9.9\"",
                        "    file: skills/I_code/stats-engine.md",
                        "    canonical: true",
                        "    summary: Stats",
                        "    display_name: Stats",
                        "    when_to_use: Stats",
                        "    inputs: [AnalysisPlan]",
                        "    outputs: [StatsReport]",
                    ]
                ),
                encoding="utf-8",
            )
            (root / "subjects" / "demo" / "qiongli-workflow" / "subjects").mkdir(parents=True)
            (root / "subjects" / "demo" / "qiongli-workflow" / "subjects" / "catalog.yaml").write_text(
                "subjects: {}\n",
                encoding="utf-8",
            )
            (root / "subjects" / "catalog.yaml").write_text(
                "\n".join(
                    [
                        "subjects:",
                        "  demo:",
                        "    display_name: Demo",
                        "    package_goal: Demo",
                        "    skill_groups:",
                        "      - order: 1",
                        "        heading: Demo",
                        "        subheading: Demo",
                        "        skill_refs: [stats-engine]",
                    ]
                ),
                encoding="utf-8",
            )
            out = root / "out"

            materialize_subject_package(
                MaterializeOptions(source=root, out=out, subject="demo", flavor="full", coverage="focused")
            )

            self.assertTrue((out / "SKILL.md").exists())
            self.assertFalse((out / "subjects" / "demo" / "qiongli-workflow" / "subjects").exists())

    def test_core_full_refinement_resources_ignore_generated_subject_payloads(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            workflow = root / "qiongli-workflow"
            (workflow / "skills" / "A").mkdir(parents=True)
            (workflow / "VERSION").write_text("v9.9.9\n", encoding="utf-8")
            (workflow / "SKILL.md").write_text("---\nname: qiongli\n---\n", encoding="utf-8")
            (workflow / "skills-core.md").write_text("# Core\n", encoding="utf-8")
            (workflow / "skills-summary.md").write_text("# Summary\n", encoding="utf-8")
            (workflow / "skills" / "A" / "question-refiner.md").write_text(
                "# Question Refiner\n\nCore question guidance.\n",
                encoding="utf-8",
            )
            (root / "skills").mkdir()
            (root / "skills" / "registry.yaml").write_text(
                "\n".join(
                    [
                        "skills:",
                        "  - id: question-refiner",
                        "    stage: A",
                        "    version: \"9.9.9\"",
                        "    file: skills/A/question-refiner.md",
                        "    canonical: true",
                        "    summary: Questions",
                        "    display_name: Questions",
                        "    when_to_use: Questions",
                        "    inputs: [Topic]",
                        "    outputs: [Question]",
                    ]
                ),
                encoding="utf-8",
            )
            (root / "subjects" / "core" / "complete" / "qiongli-workflow").mkdir(parents=True)
            (root / "subjects" / "core" / "complete" / "qiongli-workflow" / "SKILL.md").write_text(
                "generated payload\n",
                encoding="utf-8",
            )
            (root / "subjects" / "catalog.yaml").write_text(
                "\n".join(
                    [
                        "subjects:",
                        "  core:",
                        "    display_name: Core",
                        "    package_goal: Core",
                        "    skill_groups:",
                        "      - order: 1",
                        "        heading: Core",
                        "        subheading: Core",
                        "        skill_refs: [question-refiner]",
                    ]
                ),
                encoding="utf-8",
            )
            out = root / "out"

            materialize_subject_package(
                MaterializeOptions(source=root, out=out, subject="core", flavor="full", coverage="complete")
            )

            self.assertTrue((out / "subjects" / "catalog.yaml").exists())
            self.assertFalse((out / "subjects" / "core" / "complete" / "qiongli-workflow").exists())

    def test_materializes_economics_full_package_with_overlays(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            out = Path(tmp_dir) / "qiongli-workflow"

            materialize_subject_package(
                MaterializeOptions(
                    source=REPO_ROOT,
                    out=out,
                    subject="economics",
                    flavor="full",
                    coverage="focused",
                )
            )

            self.assertEqual((out / "SUBJECT").read_text(encoding="utf-8").strip(), "economics")
            skill_text = (out / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn("## Economics Workflow Map", skill_text)
            self.assertIn("### 1. Research Framing", skill_text)
            self.assertIn("### 3. Identification and Study Design", skill_text)
            self.assertIn("OpenAlex, Semantic Scholar, Crossref, PubMed, and arXiv", skill_text)
            self.assertNotIn("provider for OpenAlex and Semantic Scholar configuration", skill_text)

            registry = yaml.safe_load((out / "skills" / "registry.yaml").read_text(encoding="utf-8"))
            registry_ids = {entry["id"] for entry in registry["skills"]}
            self.assertIn("manuscript-architect", registry_ids)
            self.assertIn("stats-engine", registry_ids)
            self.assertIn("econ-identification-auditor", registry_ids)
            self.assertNotIn("prisma-checker", registry_ids)

            manuscript = (out / "skills" / "F_writing" / "manuscript-architect.md").read_text(encoding="utf-8")
            self.assertIn("## Economics Overlay", manuscript)
            self.assertIn("identification strategy", manuscript)

            stats = (out / "skills" / "I_code" / "stats-engine.md").read_text(encoding="utf-8")
            self.assertIn("## Quality Bar", stats)
            self.assertIn("clustered standard errors", stats)
            self.assertNotIn("模型选择有统计学依据", stats)
            self.assertIn("## Common Pitfalls", stats)
            self.assertIn("naive TWFE", stats)

    def test_default_economics_complete_package_keeps_core_coverage_and_overlays(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            out = Path(tmp_dir) / "qiongli-workflow"

            materialize_subject_package(
                MaterializeOptions(
                    source=REPO_ROOT,
                    out=out,
                    subject="economics",
                    flavor="full",
                )
            )

            manifest = json.loads((out / "SUBJECT_MANIFEST.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["coverage"], "complete")

            registry = yaml.safe_load((out / "skills" / "registry.yaml").read_text(encoding="utf-8"))
            registry_ids = {entry["id"] for entry in registry["skills"]}
            self.assertIn("prisma-checker", registry_ids)
            self.assertIn("citation-formatter", registry_ids)
            self.assertIn("econ-identification-auditor", registry_ids)

            self.assertTrue((out / "skills" / "domain-profiles" / "cs-ai.yaml").exists())
            self.assertTrue((out / "skills" / "domain-profiles" / "finance.yaml").exists())
            self.assertTrue((out / "skills" / "domain-profiles" / "economics.yaml").exists())
            self.assertTrue((out / "venue-profiles" / "neurips.yaml").exists())
            self.assertTrue((out / "venue-profiles" / "aer.yaml").exists())

            manuscript = (out / "skills" / "F_writing" / "manuscript-architect.md").read_text(encoding="utf-8")
            self.assertIn("## Economics Overlay", manuscript)
            stats = (out / "skills" / "I_code" / "stats-engine.md").read_text(encoding="utf-8")
            self.assertIn("clustered standard errors", stats)

    def test_economics_complete_contains_v2_method_depth(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            out = Path(tmp_dir) / "qiongli-workflow"

            materialize_subject_package(
                MaterializeOptions(
                    source=REPO_ROOT,
                    out=out,
                    subject="economics",
                    flavor="full",
                    coverage="complete",
                )
            )

            registry = yaml.safe_load((out / "skills" / "registry.yaml").read_text(encoding="utf-8"))
            registry_ids = {entry["id"] for entry in registry["skills"]}
            self.assertIn("econ-replication-package-auditor", registry_ids)

            self.assertTrue((out / "venue-profiles" / "econometrica.yaml").exists())
            self.assertTrue((out / "venue-profiles" / "jpe.yaml").exists())

            study_designer = (out / "skills" / "C_design" / "study-designer.md").read_text(encoding="utf-8")
            self.assertIn("## Economics Overlay", study_designer)
            robustness_planner = (out / "skills" / "C_design" / "robustness-planner.md").read_text(encoding="utf-8")
            self.assertIn("identification threat", robustness_planner)
            analysis_interpreter = (out / "skills" / "F_writing" / "analysis-interpreter.md").read_text(
                encoding="utf-8"
            )
            self.assertIn("economic magnitude", analysis_interpreter)
            replication_auditor = (out / "skills" / "I_code" / "econ-replication-package-auditor.md").read_text(
                encoding="utf-8"
            )
            self.assertTrue(replication_auditor.startswith("---\n"))
            self.assertIn("id: econ-replication-package-auditor", replication_auditor)
            self.assertIn("## Quality Bar", replication_auditor)

    def test_materialization_writes_subject_manifest(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            out = Path(tmp_dir) / "qiongli-workflow"

            materialize_subject_package(
                MaterializeOptions(
                    source=REPO_ROOT,
                    out=out,
                    subject="economics",
                    flavor="full",
                    coverage="focused",
                )
            )

            manifest = json.loads((out / "SUBJECT_MANIFEST.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["subject"], "economics")
            self.assertEqual(manifest["coverage"], "focused")
            self.assertEqual(manifest["flavor"], "full")
            self.assertEqual(manifest["layers"], ["core", "economics"])

    def test_composite_manifest_lists_component_layers(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            out = Path(tmp_dir) / "qiongli-workflow"
            materialize_subject_package(
                MaterializeOptions(
                    source=REPO_ROOT,
                    out=out,
                    subject="economics-accounting",
                    flavor="full",
                    coverage="complete",
                )
            )
            manifest = json.loads((out / "SUBJECT_MANIFEST.json").read_text(encoding="utf-8"))
            self.assertEqual(
                manifest["layers"],
                ["core", "economics", "accounting", "economics-accounting"],
            )

    def test_materializes_business_focused_package_with_journal_overlay(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            out = Path(tmp_dir) / "qiongli-workflow"

            materialize_subject_package(
                MaterializeOptions(
                    source=REPO_ROOT,
                    out=out,
                    subject="business",
                    flavor="full",
                    coverage="focused",
                )
            )

            manifest = json.loads((out / "SUBJECT_MANIFEST.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["layers"], ["core", "business"])
            skill_text = (out / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn("## Business Workflow Map", skill_text)
            self.assertIn("doctoral-level journal manuscripts", skill_text)

            registry = yaml.safe_load((out / "skills" / "registry.yaml").read_text(encoding="utf-8"))
            registry_ids = {entry["id"] for entry in registry["skills"]}
            self.assertIn("business-journal-positioning-auditor", registry_ids)
            self.assertIn("manuscript-architect", registry_ids)

            self.assertTrue((out / "skills" / "domain-profiles" / "business-management.yaml").exists())
            self.assertFalse((out / "skills" / "domain-profiles" / "finance.yaml").exists())
            self.assertTrue((out / "venue-profiles" / "academy-of-management-journal.yaml").exists())

            manuscript = (out / "skills" / "F_writing" / "manuscript-architect.md").read_text(encoding="utf-8")
            self.assertIn("## Business Overlay", manuscript)
            self.assertIn("doctoral-level journal contribution", manuscript)

    def test_materializes_finance_focused_package_with_risk_overlay(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            out = Path(tmp_dir) / "qiongli-workflow"

            materialize_subject_package(
                MaterializeOptions(
                    source=REPO_ROOT,
                    out=out,
                    subject="finance",
                    flavor="full",
                    coverage="focused",
                )
            )

            manifest = json.loads((out / "SUBJECT_MANIFEST.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["layers"], ["core", "finance"])
            skill_text = (out / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn("## Finance Workflow Map", skill_text)
            self.assertIn("doctoral-level journal manuscripts", skill_text)

            registry = yaml.safe_load((out / "skills" / "registry.yaml").read_text(encoding="utf-8"))
            registry_ids = {entry["id"] for entry in registry["skills"]}
            self.assertIn("finance-identification-risk-auditor", registry_ids)
            self.assertIn("stats-engine", registry_ids)

            self.assertTrue((out / "skills" / "domain-profiles" / "finance.yaml").exists())
            self.assertFalse((out / "skills" / "domain-profiles" / "business-management.yaml").exists())
            self.assertTrue((out / "venue-profiles" / "journal-of-finance.yaml").exists())

            stats = (out / "skills" / "I_code" / "stats-engine.md").read_text(encoding="utf-8")
            self.assertIn("## Quality Bar", stats)
            self.assertIn("asset pricing", stats)
            self.assertIn("look-ahead bias", stats)

    def test_materializes_political_economy_focused_package_with_mechanism_overlay(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            out = Path(tmp_dir) / "qiongli-workflow"

            materialize_subject_package(
                MaterializeOptions(
                    source=REPO_ROOT,
                    out=out,
                    subject="political-economy",
                    flavor="full",
                    coverage="focused",
                )
            )

            manifest = json.loads((out / "SUBJECT_MANIFEST.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["layers"], ["core", "political-economy"])
            skill_text = (out / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn("## Political Economy Workflow Map", skill_text)

            registry = yaml.safe_load((out / "skills" / "registry.yaml").read_text(encoding="utf-8"))
            registry_ids = {entry["id"] for entry in registry["skills"]}
            self.assertIn("political-economy-mechanism-auditor", registry_ids)
            self.assertIn("study-designer", registry_ids)

            self.assertTrue((out / "skills" / "domain-profiles" / "political-economy.yaml").exists())
            self.assertFalse((out / "skills" / "domain-profiles" / "geoeconomics.yaml").exists())
            self.assertTrue((out / "venue-profiles" / "apsr.yaml").exists())

            manuscript = (out / "skills" / "F_writing" / "manuscript-architect.md").read_text(encoding="utf-8")
            self.assertIn("## Political Economy Overlay", manuscript)
            self.assertIn("political mechanism", manuscript)

    def test_materializes_geoeconomics_focused_package_with_statecraft_overlay(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            out = Path(tmp_dir) / "qiongli-workflow"

            materialize_subject_package(
                MaterializeOptions(
                    source=REPO_ROOT,
                    out=out,
                    subject="geoeconomics",
                    flavor="full",
                    coverage="focused",
                )
            )

            manifest = json.loads((out / "SUBJECT_MANIFEST.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["layers"], ["core", "geoeconomics"])
            skill_text = (out / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn("## Geoeconomics Workflow Map", skill_text)

            registry = yaml.safe_load((out / "skills" / "registry.yaml").read_text(encoding="utf-8"))
            registry_ids = {entry["id"] for entry in registry["skills"]}
            self.assertIn("geoeconomic-statecraft-auditor", registry_ids)
            self.assertIn("venue-analyzer", registry_ids)

            self.assertTrue((out / "skills" / "domain-profiles" / "geoeconomics.yaml").exists())
            self.assertFalse((out / "skills" / "domain-profiles" / "political-economy.yaml").exists())
            self.assertTrue((out / "venue-profiles" / "international-security.yaml").exists())

            manuscript = (out / "skills" / "F_writing" / "manuscript-architect.md").read_text(encoding="utf-8")
            self.assertIn("## Geoeconomics Overlay", manuscript)
            self.assertIn("strategic economic statecraft", manuscript)

    def test_unknown_coverage_reports_clear_error(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            out = Path(tmp_dir) / "qiongli-workflow"

            with self.assertRaisesRegex(SubjectMaterializationError, "unsupported coverage"):
                materialize_subject_package(
                    MaterializeOptions(
                        source=REPO_ROOT,
                        out=out,
                        subject="economics",
                        flavor="full",
                        coverage="wide",
                    )
                )

    def test_custom_dir_appends_overlay_skill_and_profiles(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            custom_dir = root / "custom"
            (custom_dir / "overlays" / "skills").mkdir(parents=True)
            (custom_dir / "skills").mkdir(parents=True)
            (custom_dir / "domain-profiles").mkdir(parents=True)
            (custom_dir / "venue-profiles").mkdir(parents=True)
            (custom_dir / "subject.yaml").write_text(
                "\n".join(
                    [
                        "skill_refs: [custom-validity-auditor]",
                        "domain_profiles: [custom-ledger]",
                        "venue_profiles: [custom-journal]",
                        "skill_overrides:",
                        "  - skill: manuscript-architect",
                        "    overlay: overlays/skills/manuscript-architect.md",
                        "    mode: append",
                    ]
                ),
                encoding="utf-8",
            )
            (custom_dir / "skills" / "registry.yaml").write_text(
                "\n".join(
                    [
                        "skills:",
                        "  - id: custom-validity-auditor",
                        "    stage: C_design",
                        "    version: \"0.1.0\"",
                        "    file: skills/C_design/custom-validity-auditor.md",
                        "    canonical: false",
                        "    summary: Custom validity audit",
                        "    display_name: Custom Validity Auditor",
                        "    when_to_use: Custom validity checks",
                        "    inputs: [DesignSpec]",
                        "    outputs: [CustomAudit]",
                    ]
                ),
                encoding="utf-8",
            )
            (custom_dir / "skills" / "custom-validity-auditor.md").write_text(
                "# Custom Validity Auditor\n\nCustom audit body.\n",
                encoding="utf-8",
            )
            (custom_dir / "overlays" / "skills" / "manuscript-architect.md").write_text(
                "## Custom Overlay\n\nRequire local lab disclosure language.\n",
                encoding="utf-8",
            )
            (custom_dir / "domain-profiles" / "custom-ledger.yaml").write_text(
                "domain: custom-ledger\n",
                encoding="utf-8",
            )
            (custom_dir / "venue-profiles" / "custom-journal.yaml").write_text(
                "venue: custom-journal\n",
                encoding="utf-8",
            )
            out = root / "qiongli-workflow"

            materialize_subject_package(
                MaterializeOptions(
                    source=REPO_ROOT,
                    out=out,
                    subject="economics",
                    flavor="full",
                    coverage="focused",
                    custom_dir=custom_dir,
                )
            )

            registry = yaml.safe_load((out / "skills" / "registry.yaml").read_text(encoding="utf-8"))
            registry_ids = {entry["id"] for entry in registry["skills"]}
            self.assertIn("custom-validity-auditor", registry_ids)
            self.assertTrue((out / "skills" / "C_design" / "custom-validity-auditor.md").exists())
            self.assertTrue((out / "skills" / "domain-profiles" / "custom-ledger.yaml").exists())
            self.assertTrue((out / "venue-profiles" / "custom-journal.yaml").exists())
            manuscript = (out / "skills" / "F_writing" / "manuscript-architect.md").read_text(encoding="utf-8")
            self.assertIn("## Custom Overlay", manuscript)

    def test_custom_registry_duplicate_id_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            custom_dir = root / "custom"
            (custom_dir / "skills").mkdir(parents=True)
            (custom_dir / "skills" / "registry.yaml").write_text(
                "\n".join(
                    [
                        "skills:",
                        "  - id: stats-engine",
                        "    stage: I_code",
                        "    version: \"0.1.0\"",
                        "    file: skills/I_code/stats-engine.md",
                        "    canonical: false",
                    ]
                ),
                encoding="utf-8",
            )

            with self.assertRaisesRegex(SubjectMaterializationError, "duplicate custom registry id"):
                materialize_subject_package(
                    MaterializeOptions(
                        source=REPO_ROOT,
                        out=root / "out",
                        subject="economics",
                        custom_dir=custom_dir,
                    )
                )

    def test_custom_unknown_skill_ref_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            custom_dir = root / "custom"
            custom_dir.mkdir(parents=True)
            (custom_dir / "subject.yaml").write_text(
                "skill_refs: [missing-custom-skill]\n",
                encoding="utf-8",
            )

            with self.assertRaisesRegex(SubjectMaterializationError, "custom subject references unknown skills"):
                materialize_subject_package(
                    MaterializeOptions(
                        source=REPO_ROOT,
                        out=root / "out",
                        subject="economics",
                        custom_dir=custom_dir,
                    )
                )

    def test_custom_replace_sections_missing_section_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            custom_dir = root / "custom"
            (custom_dir / "overlays" / "skills").mkdir(parents=True)
            (custom_dir / "subject.yaml").write_text(
                "\n".join(
                    [
                        "skill_overrides:",
                        "  - skill: manuscript-architect",
                        "    overlay: overlays/skills/manuscript-architect.md",
                        "    mode: replace_sections",
                        "    sections: [Does Not Exist]",
                    ]
                ),
                encoding="utf-8",
            )
            (custom_dir / "overlays" / "skills" / "manuscript-architect.md").write_text(
                "## Does Not Exist\n\nReplacement.\n",
                encoding="utf-8",
            )

            with self.assertRaisesRegex(SubjectMaterializationError, "base skill missing replace_sections section"):
                materialize_subject_package(
                    MaterializeOptions(
                        source=REPO_ROOT,
                        out=root / "out",
                        subject="economics",
                        custom_dir=custom_dir,
                    )
                )

    def test_materialized_economics_filters_profiles(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            out = Path(tmp_dir) / "qiongli-workflow"

            materialize_subject_package(
                MaterializeOptions(source=REPO_ROOT, out=out, subject="economics", flavor="full", coverage="focused")
            )

            self.assertTrue((out / "skills" / "domain-profiles" / "economics.yaml").exists())
            self.assertFalse((out / "skills" / "domain-profiles" / "cs-ai.yaml").exists())
            self.assertFalse((out / "skills" / "domain-profiles" / "biomedical.yaml").exists())
            self.assertFalse((out / "skills" / "domain-profiles" / "psychology.yaml").exists())
            self.assertFalse((out / "skills" / "domain-profiles" / "finance.yaml").exists())
            self.assertTrue((out / "venue-profiles" / "aer.yaml").exists())
            self.assertFalse((out / "venue-profiles" / "neurips.yaml").exists())

    def test_materializes_economics_accounting_focused_composite(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            out = Path(tmp_dir) / "qiongli-workflow"

            materialize_subject_package(
                MaterializeOptions(
                    source=REPO_ROOT,
                    out=out,
                    subject="economics-accounting",
                    flavor="full",
                    coverage="focused",
                )
            )

            manifest = json.loads((out / "SUBJECT_MANIFEST.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["subject"], "economics-accounting")
            self.assertEqual(manifest["coverage"], "focused")

            registry = yaml.safe_load((out / "skills" / "registry.yaml").read_text(encoding="utf-8"))
            registry_ids = {entry["id"] for entry in registry["skills"]}
            self.assertIn("econ-identification-auditor", registry_ids)
            self.assertIn("accounting-measurement-auditor", registry_ids)
            self.assertIn("economics-accounting-bridge-auditor", registry_ids)
            self.assertNotIn("econ-replication-package-auditor", registry_ids)

            self.assertTrue((out / "skills" / "C_design" / "econ-identification-auditor.md").exists())
            self.assertTrue((out / "skills" / "C_design" / "accounting-measurement-auditor.md").exists())
            self.assertTrue((out / "skills" / "domain-profiles" / "economics.yaml").exists())
            self.assertTrue((out / "skills" / "domain-profiles" / "accounting.yaml").exists())
            self.assertFalse((out / "skills" / "domain-profiles" / "cs-ai.yaml").exists())
            self.assertTrue((out / "venue-profiles" / "qje.yaml").exists())
            self.assertTrue((out / "venue-profiles" / "accounting-review.yaml").exists())
            self.assertFalse((out / "venue-profiles" / "neurips.yaml").exists())

            manuscript = (out / "skills" / "F_writing" / "manuscript-architect.md").read_text(encoding="utf-8")
            self.assertIn("## Economics and Accounting Overlay", manuscript)
            stats = (out / "skills" / "I_code" / "stats-engine.md").read_text(encoding="utf-8")
            self.assertIn("archival accounting", stats)

    def test_materializes_accounting_focused_package(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            out = Path(tmp_dir) / "qiongli-workflow"
            materialize_subject_package(
                MaterializeOptions(source=REPO_ROOT, out=out, subject="accounting", flavor="full", coverage="focused")
            )
            registry = yaml.safe_load((out / "skills" / "registry.yaml").read_text(encoding="utf-8"))
            registry_ids = {entry["id"] for entry in registry["skills"]}
            self.assertIn("accounting-measurement-auditor", registry_ids)
            self.assertNotIn("econ-identification-auditor", registry_ids)
            self.assertTrue((out / "skills" / "domain-profiles" / "accounting.yaml").exists())
            self.assertFalse((out / "skills" / "domain-profiles" / "economics.yaml").exists())
            manuscript = (out / "skills" / "F_writing" / "manuscript-architect.md").read_text(encoding="utf-8")
            self.assertIn("## Accounting Overlay", manuscript)
            self.assertTrue((out / "roles" / "pi.yaml").exists())
            self.assertTrue((out / "agents" / "openai.yaml").exists())
            self.assertTrue((out / "templates" / "agent-run-packet.json").exists())
            self.assertTrue((out / "templates" / "agent-review-packet.md").exists())
            self.assertTrue((out / "templates" / "agent-handoff.md").exists())
            self.assertTrue((out / "templates" / "worker-run-packet.json").exists())
            self.assertTrue((out / "templates" / "worker-review-packet.md").exists())
            self.assertTrue((out / "templates" / "worker-merge-report.md").exists())
            for template_name in (
                "paper-note.md",
                "paper-reading-summary.md",
                "paper-reading-matrix.md",
            ):
                self.assertTrue(
                    (out / "templates" / template_name).exists(),
                    msg=f"missing B2 paper-read template in focused package: {template_name}",
                )

    def test_focused_packages_include_linked_forms_without_copying_unrelated_files(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            for flavor in ("desktop", "full"):
                out = Path(tmp) / flavor
                materialize_subject_package(MaterializeOptions(
                    source=REPO_ROOT, out=out, subject="economics", coverage="focused", flavor=flavor,
                ))
                self.assertFalse([link for link in audit_package_resource_links(out)
                                  if link.target.startswith("templates/")])
                for name in ("appraisal.md", "synthesis.md", "revision.md"):
                    self.assertEqual((out / "templates" / name).read_bytes(),
                                     (REPO_ROOT / "content/templates" / name).read_bytes())
                self.assertFalse((out / "templates/CLAUDE.project.md").exists())
                self.assertFalse((out / "templates/context-manifest.json").exists())

    def assert_workflow_menu(self, entry: str) -> None:
        names = {path.name for path in (REPO_ROOT / "content/workflow/workflows").glob("*.md")}
        self.assertCountEqual(re.findall(r"`workflows/([\w-]+\.md)`", entry), names - {"qiongli.md"})
        self.assertLess(entry.index("## Reply only comes first"), entry.index("## Route by intent"))

    def test_focused_routes_and_configs_resolve_with_only_selected_subjects(self) -> None:
        content = REPO_ROOT / "content"
        catalog = yaml.safe_load((content / "subjects/catalog.yaml").read_text())["subjects"]
        shared = yaml.safe_load((content / "standards/mcp-agent-capability-map.yaml").read_text())
        canonical = {s["id"] for s in yaml.safe_load((content / "skills/registry.yaml").read_text())["skills"]
                     if s["canonical"]}
        for subject, spec in catalog.items():
            if subject == "core":
                continue
            for flavor in ("desktop", "full"):
                with self.subTest(subject=subject, flavor=flavor), tempfile.TemporaryDirectory() as tmp:
                    out = Path(tmp) / "qiongli"
                    materialize_subject_package(MaterializeOptions(
                        source=REPO_ROOT, out=out, subject=subject, coverage="focused", flavor=flavor,
                    ))
                    self.assertEqual(audit_package_resource_links(out), [])
                    entry = (out / "SKILL.md").read_text()
                    self.assert_workflow_menu(entry)
                    self.assertNotIn("active_subject: auto", entry)
                    self.assertIn("references/discipline-guidance.md", entry)
                    profiles = {p.stem for p in (out / "skills/domain-profiles").glob("*.yaml")}
                    self.assertEqual(profiles, set(spec["domain_profiles"]))
                    for profile in profiles:
                        self.assertIn(f"`skills/domain-profiles/{profile}.yaml`", entry)
                    cards = yaml.safe_load((out / "skills/registry.yaml").read_text())["skills"]
                    ids = {card["id"] for card in cards}
                    checks = {item["skill"] for item in spec["skill_overrides"]}
                    self.assertEqual(ids, canonical | checks | set(spec["subject_specific_skill_refs"]))
                    for card in cards:
                        self.assertTrue((out / card["file"]).is_file(), card["file"])
                        self.assertTrue(set(card["depends_on"]) <= ids, card["id"])
                        if card["id"] in spec["subject_specific_skill_refs"]:
                            self.assertIn(card["file"], entry)
                        if "alias_of" in card:
                            self.assertIn(card["alias_of"], canonical)
                    optional = set()
                    for guide in (out / "references").rglob("*.md"):
                        optional.update(re.findall(r"Optional subject check · `skills/[^/]+/([\w-]+)\.md`",
                                                   guide.read_text()))
                    self.assertEqual(optional, checks - canonical)
                    config = yaml.safe_load((out / "standards/subject-refinement-contract.yaml").read_text())
                    for key in ("overlays", "subject_skills", "method_lenses"):
                        self.assertEqual(config[key], {})
                    index = (out / "standards/mcp-agent-capability-map.yaml").read_text()
                    capabilities = yaml.safe_load(index)
                    for key in ("task_skill_mapping", "task_execution"):
                        self.assertEqual(capabilities[key], shared[key])
                    for name in ("task-routes.md", "workflow-contract.md"):
                        self.assertEqual((out / "references" / name).read_bytes(),
                                         (content / "workflow/references" / name).read_bytes())
                    contract = "standards/research-workflow-contract.yaml"
                    self.assertEqual((out / contract).read_bytes(), (content / contract).read_bytes())
                    self.assertEqual(set(capabilities["skill_registry"]), canonical | checks)
                    self.assertEqual(capabilities["skill_catalog"], {
                        name: shared["skill_catalog"][name] for name in canonical | checks
                    })
                    for item in re.findall(r'"((?:skills|roles|templates)/[^"]+)"', index):
                        self.assertTrue((out / item).is_file(), item)
                    if flavor == "desktop":
                        self.assertIn("## Template index", (out / "skills-core.md").read_text())
                        self.assertLessEqual(sum(p.is_file() for p in out.rglob("*")), 180)
                    else:
                        for name in spec["template_refs"]:
                            self.assertTrue((out / "templates" / name).is_file(), name)

    def test_focused_projection_rejects_missing_required_resources(self) -> None:
        assemble = distribution.assemble_subject
        for resource in ("skills/Z_cross_cutting/self-critique.md", "skills/domain-profiles/business-management.yaml"):
            with self.subTest(resource=resource), tempfile.TemporaryDirectory() as tmp:
                def omit_required_file(options):
                    assemble(options)
                    (options.out / resource).unlink()

                with patch.object(distribution, "assemble_subject", omit_required_file):
                    with self.assertRaisesRegex(SubjectMaterializationError, re.escape(resource)):
                        materialize_subject_package(MaterializeOptions(
                            source=REPO_ROOT, out=Path(tmp) / "out", subject="business",
                            coverage="focused", flavor="desktop",
                        ))

    def test_focused_template_links_do_not_allow_untrusted_sources(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "out"
            source = Path(tmp) / "source"
            root.mkdir()
            source.mkdir()
            outside = Path(tmp) / "outside.md"
            outside.write_text("private")
            (source / "alias.md").symlink_to(outside)
            for target in ("../outside.md", "alias.md", "CLAUDE.project.md", "missing.md"):
                (root / "SKILL.md").write_text(f"`templates/{target}`")
                with self.assertRaisesRegex(ValueError, "focused template"):
                    distribution.include_linked_templates(root, source)
            self.assertFalse((root / "templates").exists())

    def test_materializes_core_desktop_package_under_file_budget(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            out = Path(tmp_dir) / "qiongli"

            materialize_subject_package(
                MaterializeOptions(source=REPO_ROOT, out=out, subject="core", flavor="desktop")
            )

            files = [path for path in out.rglob("*") if path.is_file()]
            self.assertLessEqual(len(files), 180)
            self.assertEqual((out / "SUBJECT").read_text(encoding="utf-8").strip(), "core")
            self.assertTrue((out / "skills" / "registry.yaml").exists())
            self.assertTrue((out / "roles" / "pi.yaml").exists())
            self.assertTrue((out / "agents" / "openai.yaml").exists())
            self.assertTrue((out / "templates" / "agent-run-packet.json").exists())
            self.assertTrue((out / "templates" / "agent-review-packet.md").exists())
            self.assertTrue((out / "templates" / "agent-handoff.md").exists())
            self.assertFalse((out / "templates" / "code").exists())
            self.assertFalse((out / "skills" / "F_writing" / "manuscript-architect.md").exists())

            self.assertEqual(audit_package_resource_links(out), [])
            index = (out / "skills-core.md").read_text(encoding="utf-8")
            summary = (out / "skills-summary.md").read_text(encoding="utf-8")
            self.assert_workflow_menu((out / "SKILL.md").read_text())
            self.assertEqual(summary.count("`skills-core.md` (§ "), 20)
            guides = {p.name for p in (out / "references/methods").glob("*.md")}
            source_guides = REPO_ROOT / "content/workflow/references/methods"
            self.assertEqual(guides, {p.name for p in source_guides.glob("*.md")})
            for guide in guides:
                self.assertIn(f"`references/methods/{guide}`", index)
            books = {
                p.relative_to(out).as_posix(): p.read_bytes()
                for p in (out / "templates/sets").glob("*.md")
            }
            self.assertTrue(books)
            all_books = b"\n".join(books.values())
            for source in (REPO_ROOT / "content/templates").glob("*.*"):
                standalone = out / "templates" / source.name
                section = (f"## Template {source.stem}\n\n".encode() + source.read_bytes()
                           + f"\n<!-- end {source.stem} -->".encode())
                self.assertEqual(all_books.count(section), int(not standalone.exists()), source.name)
                if standalone.exists():
                    self.assertEqual(standalone.read_bytes(), source.read_bytes(), source.name)
                else:
                    self.assertIn(source.stem, index)
            mapping = (out / "standards/mcp-agent-capability-map.yaml").read_text(encoding="utf-8")
            for target in re.findall(r'"(templates/[\w.-]+)"', mapping):
                self.assertTrue((out / target).is_file(), target)
            for file in out.rglob("*.md"):
                text = file.read_text(encoding="utf-8")
                for name in re.findall(r"`skills-core.md` \(§ ([\w-]+)\)", text):
                    self.assertEqual(index.count(f"\n## {name}\n"), 1, file)
                for target, name in re.findall(r"`(templates/sets/[\w-]+\.md)` \(Template ([\w-]+)\)", text):
                    self.assertIn(f"## Template {name}\n".encode(), books[target], file)

    def test_desktop_rejects_unknown_links_and_overflow_without_dropping_files(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            out = Path(tmp_dir) / "qiongli"
            options = MaterializeOptions(source=REPO_ROOT, out=out, subject="core", flavor="desktop")
            distribution.assemble_subject(options)
            with patch.object(distribution, "assemble_subject"):
                for i in range(181):
                    (out / "templates" / f"custom-{i}.md").touch()
                with self.assertRaisesRegex(SubjectMaterializationError, "limit is 180"):
                    materialize_subject_package(options)
                self.assertEqual(len(list((out / "templates").glob("custom-*.md"))), 181)

        with tempfile.TemporaryDirectory() as tmp_dir:
            out = Path(tmp_dir) / "qiongli"
            options = MaterializeOptions(source=REPO_ROOT, out=out, subject="core", flavor="desktop")
            distribution.assemble_subject(options)
            (out / "extra.md").write_text("`skills/C_design/nonexistent.md`", encoding="utf-8")
            with patch.object(distribution, "assemble_subject"):
                with self.assertRaisesRegex(SubjectMaterializationError, "nonexistent.md"):
                    materialize_subject_package(options)

    def test_replace_sections_requires_declared_base_section(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            (root / "qiongli-workflow" / "skills" / "I_code").mkdir(parents=True)
            (root / "qiongli-workflow" / "skills" / "I_code" / "stats-engine.md").write_text(
                "# Stats Engine\n\n## Present\nbase\n",
                encoding="utf-8",
            )
            (root / "qiongli-workflow" / "VERSION").write_text("v9.9.9\n", encoding="utf-8")
            for rel in ("workflows", "references", "templates", "standards", "roles", "venue-profiles"):
                (root / "qiongli-workflow" / rel).mkdir(parents=True)
            (root / "qiongli-workflow" / "SKILL.md").write_text("---\nname: qiongli\n---\n", encoding="utf-8")
            (root / "qiongli-workflow" / "skills-core.md").write_text("# Core\n", encoding="utf-8")
            (root / "qiongli-workflow" / "skills-summary.md").write_text("# Summary\n", encoding="utf-8")
            (root / "skills").mkdir()
            (root / "skills" / "registry.yaml").write_text(
                "\n".join(
                    [
                        "skills:",
                        "  - id: stats-engine",
                        "    stage: I_code",
                        "    version: \"9.9.9\"",
                        "    file: skills/I_code/stats-engine.md",
                        "    canonical: true",
                        "    summary: Stats",
                        "    display_name: Stats",
                        "    when_to_use: Stats",
                        "    summary_zh: Stats",
                        "    display_name_zh: Stats",
                        "    when_to_use_zh: Stats",
                        "    inputs: [AnalysisPlan]",
                        "    outputs: [StatsReport]",
                    ]
                ),
                encoding="utf-8",
            )
            (root / "subjects" / "demo" / "overlays" / "skills").mkdir(parents=True)
            (root / "subjects" / "demo" / "overlays" / "skills" / "stats-engine.md").write_text(
                "## Missing\nreplacement\n",
                encoding="utf-8",
            )
            (root / "subjects" / "catalog.yaml").write_text(
                "\n".join(
                    [
                        "subjects:",
                        "  demo:",
                        "    display_name: Demo",
                        "    package_goal: Demo",
                        "    skill_overrides:",
                        "      - skill: stats-engine",
                        "        overlay: overlays/skills/stats-engine.md",
                        "        mode: replace_sections",
                        "        sections: [Missing]",
                        "    skill_groups:",
                        "      - order: 1",
                        "        heading: Demo",
                        "        subheading: Demo",
                        "        skill_refs: [stats-engine]",
                    ]
                ),
                encoding="utf-8",
            )

            with self.assertRaisesRegex(SubjectMaterializationError, "Missing"):
                materialize_subject_package(
                    MaterializeOptions(source=root, out=root / "out", subject="demo", flavor="full")
                )


if __name__ == "__main__":
    unittest.main()
