from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

import yaml

from qiongli.source_layout import RepoLayout
from scripts.validate_marketplace_install import _validate_claude_desktop_artifact

from tests._isolation import isolate_legacy_build as setUpModule


REPO_ROOT = Path(__file__).resolve().parents[1]
BUILD_ARTIFACTS_PATH = RepoLayout(REPO_ROOT).scripts / "build_plugin_artifacts.py"


def _load_build_artifacts_module():
    spec = importlib.util.spec_from_file_location("build_plugin_artifacts", BUILD_ARTIFACTS_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Unable to load {BUILD_ARTIFACTS_PATH}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


class ClaudeDesktopSkillArtifactTests(unittest.TestCase):
    DESKTOP_FILE_BUDGET = 180

    @classmethod
    def setUpClass(cls) -> None:
        cls.build_module = _load_build_artifacts_module()

    def test_build_artifacts_creates_claude_desktop_skill_zip(self) -> None:
        tag = (RepoLayout(REPO_ROOT).workflow / "VERSION").read_text(encoding="utf-8").strip()
        is_prerelease = self.build_module._is_prerelease_tag(tag)
        skill_name = "qiongli-next" if is_prerelease else "qiongli"
        artifact_prefix = "qiongli-next" if is_prerelease else "qiongli"
        core_artifact_name = f"{artifact_prefix}-claude-desktop-skill-core-{tag}.zip"

        with tempfile.TemporaryDirectory() as tmp:
            if self.build_module.parse_release_version(tag).release_line == "native-2x":
                # Legacy plugin releases remain disabled. Exercise the same standalone
                # Desktop ZIP builder against the current content and tag.
                with self.assertRaisesRegex(ValueError, "does not support release line native-2x"):
                    self.build_module.build_artifacts(REPO_ROOT, tag, Path(tmp))
                artifacts = self.build_module._build_claude_desktop_skills(
                    REPO_ROOT, tag, Path(tmp), Path(tmp) / "work"
                )
            else:
                artifacts = self.build_module.build_artifacts(REPO_ROOT, tag, Path(tmp))

            desktop_artifacts = {
                artifact.name: artifact
                for artifact in artifacts
                if "claude-desktop-skill" in artifact.name and artifact.suffix == ".zip"
            }
            if is_prerelease:
                expected_desktop_artifacts = [core_artifact_name]
            else:
                expected_desktop_artifacts = [
                    f"qiongli-claude-desktop-skill-{subject}-{tag}.zip"
                    for subject in self.build_module._desktop_subjects(REPO_ROOT)
                ]
                expected_desktop_artifacts.append(f"qiongli-claude-desktop-skill-{tag}.zip")
            self.assertEqual(
                sorted(expected_desktop_artifacts),
                sorted(desktop_artifacts),
            )

            for artifact in desktop_artifacts.values():
                with zipfile.ZipFile(artifact) as archive:
                    subject = archive.read(f"{skill_name}/SUBJECT").decode("utf-8").strip()
                _validate_claude_desktop_artifact(artifact, tag, subject, skill_name=skill_name)

            with zipfile.ZipFile(desktop_artifacts[core_artifact_name]) as archive:
                names = set(archive.namelist())
                file_names = [name for name in names if not name.endswith("/")]

                self.assertIn(f"{skill_name}/SKILL.md", names)
                self.assertIn(f"{skill_name}/VERSION", names)
                self.assertIn(f"{skill_name}/SUBJECT", names)
                self.assertIn(f"{skill_name}/skills-core.md", names)
                self.assertIn(f"{skill_name}/skills-summary.md", names)
                self.assertEqual(len(names), len(archive.namelist()))
                self.assertIsNone(archive.testzip())
                self.assertIn(f"{skill_name}/references/methods/variables.md", names)
                self.assertIn(f"{skill_name}/templates/sets/design.md", names)
                self.assertIn(b"## Template preregistration-template\n",
                              archive.read(f"{skill_name}/templates/sets/design.md"))
                self.assertIn(f"{skill_name}/skills/registry.yaml", names)
                self.assertIn(f"{skill_name}/workflows/paper.md", names)
                for source in ("workflow/references/task-routes.md", "workflow/references/workflow-contract.md",
                               "standards/research-workflow-contract.yaml", "standards/mcp-agent-capability-map.yaml"):
                    self.assertEqual(archive.read(f"{skill_name}/{source.removeprefix('workflow/')}"),
                                     (REPO_ROOT / "content" / source).read_bytes(), source)
                self.assertNotIn(f"{skill_name}/.claude-plugin/plugin.json", names)
                self.assertFalse(any(name.startswith(f"{skill_name}/commands/") for name in names))
                self.assertLessEqual(len(file_names), self.DESKTOP_FILE_BUDGET)

                detailed_skill_specs = [
                    name
                    for name in file_names
                    if name.startswith(f"{skill_name}/skills/")
                    and name != f"{skill_name}/skills/registry.yaml"
                    and name.endswith(".md")
                ]
                self.assertEqual([], detailed_skill_specs)

                skill_text = archive.read(f"{skill_name}/SKILL.md").decode("utf-8")
                provider = archive.read(f"{skill_name}/references/literature-provider-routing.md").decode("utf-8")
                subject_text = archive.read(f"{skill_name}/SUBJECT").decode("utf-8").strip()
                version_text = archive.read(f"{skill_name}/VERSION").decode("utf-8").strip()

        self.assertIn(f"name: {skill_name}", skill_text)
        if is_prerelease:
            self.assertIn(f"${skill_name}", skill_text)
        self.assertIn("Core Workflow Map", skill_text)
        self.assertIn("provider_connected", skill_text)
        self.assertIn("strategy_only", skill_text)
        self.assertIn("`references/literature-provider-routing.md`", skill_text)
        for detail in ("MCP settings UI", "qiongli_config_status", "qiongli_configure_provider",
                       "qiongli_save_provider_config", "qiongli-literature-provider.mcpb",
                       "manual Desktop install", "manual MCP install", "workflows/prompts/templates",
                       "qiongli mcp serve --transport stdio --profile full", "setup guidance without writing",
                       "user enters keys only on that page", "may still return setup unavailable",
                       "never launches model processes itself"):
            self.assertIn(detail, provider)
        self.assertNotIn("qiongli_task_run", skill_text)
        self.assertNotIn("qiongli provider setup", skill_text)
        self.assertIn("OpenAlex", skill_text)
        self.assertIn("Semantic Scholar", skill_text)
        self.assertIn("Crossref", skill_text)
        self.assertIn("PubMed", skill_text)
        self.assertIn("OpenAlex, Semantic Scholar, Crossref, PubMed, and arXiv", skill_text)
        self.assertNotIn("provider for OpenAlex and Semantic Scholar configuration", skill_text)
        self.assertIn("Platform-native search alone is `native_only`, not `provider_connected`", skill_text)
        self.assertIn("if no provider MCP/MCPB and no platform-native search is available", skill_text)
        self.assertNotIn("skills/[stage]/[skill-name].md", skill_text)
        self.assertEqual("core", subject_text)
        self.assertEqual(tag, version_text)

    def test_core_desktop_without_pyyaml_uses_the_same_compact_layout(self) -> None:
        # Import the actual builder without site packages. A mock after import
        # cannot detect eager dependencies on PyYAML in other registry readers.
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "qiongli"
            subprocess.run(
                [sys.executable, "-I", "-S", "-c", """
import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd()))
from tooling.scripts import build_plugin_artifacts as builder
assert builder.materialize_subject_package is None
builder._copy_claude_desktop_skill(Path.cwd(), Path(sys.argv[1]), "core")
""", str(out)],
                cwd=REPO_ROOT,
                check=True,
            )
            self.assertLessEqual(sum(p.is_file() for p in out.rglob("*")), self.DESKTOP_FILE_BUDGET)
            self.assertTrue((out / "templates/sets/design.md").is_file())
            self.assertTrue((out / "references/methods/variables.md").is_file())
            self.assertFalse((out / "templates/code").exists())
            regular = Path(tmp) / "regular"
            self.build_module._copy_claude_desktop_skill(REPO_ROOT, regular, "core")

            def files(base):
                return {p.relative_to(base) for p in base.rglob("*") if p.is_file()}

            self.assertEqual(files(out), files(regular))
            self.assertEqual((out / "SKILL.md").read_bytes(), (regular / "SKILL.md").read_bytes())
            self.assertEqual(yaml.safe_load((out / "skills/registry.yaml").read_text()),
                             yaml.safe_load((regular / "skills/registry.yaml").read_text()))
            metadata = json.loads((out / "SUBJECT_MANIFEST.json").read_text())
            self.assertEqual(metadata, json.loads((regular / "SUBJECT_MANIFEST.json").read_text()))
            marker = metadata["adaptive_subject_refinement"]
            self.assertTrue(marker["enabled"])
            self.assertTrue((out / marker["contract"]).is_file())
            index = marker["resource_index"]
            self.assertEqual(yaml.safe_load((out / index).read_text()),
                             yaml.safe_load((regular / index).read_text()))

    def test_core_fallback_rejects_incomplete_subjects_and_dangling_overrides(self):
        source = (REPO_ROOT / "content/subjects/catalog.yaml").read_text()
        with tempfile.TemporaryDirectory() as tmp:
            catalog = Path(tmp) / "catalog.yaml"
            for marker, replacement in (("  accounting:", "  other:"), ("*design_check", "*lost"),
                                        ("    venue_profiles:", "    missing:"),
                                        ("&design_check", "&manuscript_check"),
                                        ("    package_goal:", "    display_name:")):
                with self.subTest(marker=marker):
                    catalog.write_text(source.replace(marker, replacement, 1))
                    with self.assertRaises(ValueError):
                        self.build_module._fallback_refinement_index(catalog)

    def test_focused_desktop_fallback_matches_catalog_cards_and_templates(self) -> None:
        def payload(root):
            return {p.relative_to(root): p.read_bytes()
                    for p in [*(root / "templates").rglob("*"), *(root / "skills").rglob("*.md"),
                              *(root / "standards").glob("*.yaml"), *(root / "venue-profiles").glob("*.yaml"),
                              *(root / "skills/domain-profiles").glob("*.yaml")]
                    if p.is_file()}

        module = self.build_module
        with tempfile.TemporaryDirectory() as tmp:
            source = module._build_materialize_source(REPO_ROOT, Path(tmp))
            subprocess.run(
                [sys.executable, "-I", "-S", "-c", """
import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd()))
from tooling.scripts import build_plugin_artifacts as builder
assert builder.materialize_subject_package is None
source = Path(sys.argv[1])
for subject in sorted(set(builder.FALLBACK_SUBJECT_LAYERS) - {"core"}):
    builder._copy_claude_desktop_skill_without_pyyaml(source, source.parent / f"fallback-{subject}", subject)
""", str(source)], cwd=REPO_ROOT, check=True,
            )
            for subject in sorted(set(module.FALLBACK_SUBJECT_LAYERS) - {"core"}):
                with self.subTest(subject=subject):
                    regular = Path(tmp) / subject
                    fallback = Path(tmp) / f"fallback-{subject}"
                    module.materialize_subject_package(module.MaterializeOptions(
                        source=source, out=regular, subject=subject, flavor="desktop", coverage="focused",
                    ))
                    self.assertEqual((regular / "SKILL.md").read_bytes(), (fallback / "SKILL.md").read_bytes())
                    self.assertEqual(yaml.safe_load((regular / "skills/registry.yaml").read_text()),
                                     yaml.safe_load((fallback / "skills/registry.yaml").read_text()))
                    self.assertLessEqual(sum(p.is_file() for p in fallback.rglob("*")), self.DESKTOP_FILE_BUDGET)
                    self.assertEqual(payload(regular), payload(fallback))
                    self.assertTrue((fallback / "templates/revision.md").is_file())
                    self.assertTrue((fallback / "templates/synthesis.md").is_file())

    def test_fallback_rejects_unknown_skill_groups_and_unsafe_registry_paths(self):
        module = self.build_module
        catalog = module._catalog_blocks(REPO_ROOT / "content/subjects/catalog.yaml")
        catalog["economics"]["skill_groups"] = catalog["economics"]["skill_groups"].replace(
            "*literature", "*missing"
        )
        with self.assertRaisesRegex(ValueError, "alias"):
            module._fallback_groups(catalog, "economics")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "skills").mkdir()
            registry = root / "skills/registry.yaml"
            record = "  - id: test-card\n    file: skills/A_framing/test-card.md\n"
            for bad in (record * 2, record.replace("A_framing", ".."), record.replace("test-card.md", "other.md")):
                registry.write_text("skills:\n" + bad)
                with self.assertRaisesRegex(ValueError, "registry"):
                    module._fallback_registry_entries(root)

    def test_build_artifacts_creates_economics_desktop_skill_zip(self) -> None:
        tag = (RepoLayout(REPO_ROOT).workflow / "VERSION").read_text(encoding="utf-8").strip()

        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            economics_artifact = self.build_module._build_claude_desktop_skill(
                REPO_ROOT, tag, tmp_path, tmp_path / "work", "economics"
            )

            with zipfile.ZipFile(economics_artifact) as archive:
                names = set(archive.namelist())
                file_names = [name for name in names if not name.endswith("/")]

                self.assertIn("qiongli/SUBJECT", names)
                self.assertIn("qiongli/skills/C_design/econ-identification-auditor.md", names)
                self.assertIn("qiongli/skills/F_writing/manuscript-architect.md", names)
                self.assertIn("qiongli/skills/I_code/stats-engine.md", names)
                self.assertIn("qiongli/skills/domain-profiles/economics.yaml", names)
                self.assertNotIn("qiongli/skills/domain-profiles/cs-ai.yaml", names)
                self.assertNotIn("qiongli/venue-profiles/acl.yaml", names)
                self.assertLessEqual(len(file_names), self.DESKTOP_FILE_BUDGET)

                subject_text = archive.read("qiongli/SUBJECT").decode("utf-8").strip()
                manuscript_text = archive.read("qiongli/skills/F_writing/manuscript-architect.md").decode("utf-8")
                stats_text = archive.read("qiongli/skills/I_code/stats-engine.md").decode("utf-8")

        self.assertEqual("economics", subject_text)
        self.assertIn("## Economics Overlay", manuscript_text)
        self.assertIn("Naive TWFE under staggered adoption", stats_text)

    def test_build_artifacts_creates_business_and_finance_desktop_skill_zips(self) -> None:
        tag = (RepoLayout(REPO_ROOT).workflow / "VERSION").read_text(encoding="utf-8").strip()

        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            business_artifact = self.build_module._build_claude_desktop_skill(
                REPO_ROOT, tag, tmp_path, tmp_path / "business-work", "business"
            )
            finance_artifact = self.build_module._build_claude_desktop_skill(
                REPO_ROOT, tag, tmp_path, tmp_path / "finance-work", "finance"
            )

            with zipfile.ZipFile(business_artifact) as archive:
                business_names = set(archive.namelist())
                business_file_names = [name for name in business_names if not name.endswith("/")]
                business_subject = archive.read("qiongli/SUBJECT").decode("utf-8").strip()
                business_skill = archive.read(
                    "qiongli/skills/C_design/business-journal-positioning-auditor.md"
                ).decode("utf-8")

            with zipfile.ZipFile(finance_artifact) as archive:
                finance_names = set(archive.namelist())
                finance_file_names = [name for name in finance_names if not name.endswith("/")]
                finance_subject = archive.read("qiongli/SUBJECT").decode("utf-8").strip()
                finance_skill = archive.read(
                    "qiongli/skills/C_design/finance-identification-risk-auditor.md"
                ).decode("utf-8")

        self.assertEqual("business", business_subject)
        self.assertIn("qiongli/skills/domain-profiles/business-management.yaml", business_names)
        self.assertIn("qiongli/venue-profiles/academy-of-management-journal.yaml", business_names)
        self.assertIn("doctoral-level journal contribution", business_skill)
        self.assertLessEqual(len(business_file_names), self.DESKTOP_FILE_BUDGET)

        self.assertEqual("finance", finance_subject)
        self.assertIn("qiongli/skills/domain-profiles/finance.yaml", finance_names)
        self.assertIn("qiongli/venue-profiles/journal-of-finance.yaml", finance_names)
        self.assertIn("risk-adjusted", finance_skill)
        self.assertLessEqual(len(finance_file_names), self.DESKTOP_FILE_BUDGET)


if __name__ == "__main__":
    unittest.main()
