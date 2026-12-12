from __future__ import annotations

import contextlib
import io
import json
import os
import tempfile
import unittest
from pathlib import Path

import yaml

from qiongli.source_layout import RepoLayout
from unittest import mock

from qiongli.universal_installer import (
    InstallOptions,
    RemoveOptions,
    TARGET_CHOICES,
    clean,
    clean_global_legacy_skills,
    cleanup_legacy_surfaces_after_plugin_upgrade,
    install,
    remove,
)

from tests._isolation import isolate as setUpModule


REPO_ROOT = Path(__file__).resolve().parents[1]


def _isolated_qiongli_env(root: Path, *, path: str = "") -> dict[str, str]:
    home = root / "home"
    return {
        "HOME": str(home),
        "USERPROFILE": str(home),
        "CODEX_HOME": str(root / "codex-home"),
        "CLAUDE_CODE_HOME": str(root / "claude-home"),
        "ANTIGRAVITY_HOME": str(root / "antigravity-home"),
        "HERMES_HOME": str(root / "hermes-home"),
        "QIONGLI_CODEX_MARKETPLACE_PATH": str(root / ".agents" / "plugins" / "marketplace.json"),
        "QIONGLI_CLAUDE_PLUGIN_PARENT": str(root / ".qiongli" / "plugins" / "claude-code"),
        "QIONGLI_ANTIGRAVITY_PLUGIN_PARENT": str(root / ".qiongli" / "plugins" / "antigravity"),
        "CLAUDE_CODE_CONFIG_PATH": str(root / ".claude.json"),
        "ANTIGRAVITY_CONFIG_PATH": str(root / ".gemini" / "config" / "mcp_config.json"),
        "HERMES_CONFIG_PATH": str(root / "hermes-home" / "settings.json"),
        "QIONGLI_CONFIG_HOME": str(root / ".qiongli-config"),
        "PATH": path,
    }


class UniversalInstallerTests(unittest.TestCase):
    def test_isolated_env_routes_install_surfaces_to_sandbox(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            env = _isolated_qiongli_env(temp_root)

        host_home = str(Path.home())
        install_keys = [
            "HOME",
            "CODEX_HOME",
            "CLAUDE_CODE_HOME",
            "ANTIGRAVITY_HOME",
            "HERMES_HOME",
            "QIONGLI_CODEX_MARKETPLACE_PATH",
            "QIONGLI_CLAUDE_PLUGIN_PARENT",
            "QIONGLI_ANTIGRAVITY_PLUGIN_PARENT",
            "CLAUDE_CODE_CONFIG_PATH",
            "ANTIGRAVITY_CONFIG_PATH",
            "HERMES_CONFIG_PATH",
            "QIONGLI_CONFIG_HOME",
        ]
        for key in install_keys:
            self.assertTrue(env[key].startswith(str(temp_root)), key)
            self.assertFalse(env[key].startswith(host_home), key)
        self.assertNotIn("OPENAI_API_KEY", env)
        self.assertNotIn("ANTHROPIC_API_KEY", env)

    def test_supported_install_targets_drop_gemini_cli(self) -> None:
        self.assertNotIn("gemini", TARGET_CHOICES)
        self.assertEqual(("codex", "claude", "antigravity", "hermes", "all", "auto"), TARGET_CHOICES)

    def test_auto_target_installs_only_detected_client_cli(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            project_dir = temp_root / "project"
            project_dir.mkdir(parents=True)
            env = _isolated_qiongli_env(temp_root)
            stdout = io.StringIO()

            def fake_which(name: str) -> str | None:
                if name == "codex":
                    return "/usr/local/bin/codex"
                return None

            with mock.patch.dict(os.environ, env, clear=True):
                with mock.patch("qiongli.universal_installer.shutil.which", side_effect=fake_which):
                    with contextlib.redirect_stdout(stdout):
                        result = install(
                            InstallOptions(
                                repo_root=REPO_ROOT,
                                project_dir=project_dir,
                                target="auto",
                                profile="partial",
                            )
                        )

            self.assertEqual(result, 0)
            self.assertTrue((temp_root / "codex-home" / "skills" / "qiongli-workflow" / "SKILL.md").is_file())
            self.assertFalse((temp_root / "claude-home" / "skills" / "qiongli-workflow" / "SKILL.md").exists())
            self.assertFalse((temp_root / "antigravity-home" / "skills" / "qiongli-workflow" / "SKILL.md").exists())
            self.assertFalse((temp_root / "hermes-home" / "skills" / "qiongli-workflow" / "SKILL.md").exists())
            self.assertIn("target:  auto", stdout.getvalue())

    def test_auto_target_fails_when_no_client_cli_is_detected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            project_dir = temp_root / "project"
            project_dir.mkdir(parents=True)
            env = _isolated_qiongli_env(temp_root)

            with mock.patch.dict(os.environ, env, clear=True):
                with mock.patch("qiongli.universal_installer.shutil.which", return_value=None):
                    with self.assertRaisesRegex(ValueError, "--target auto"):
                        install(
                            InstallOptions(
                                repo_root=REPO_ROOT,
                                project_dir=project_dir,
                                target="auto",
                                profile="partial",
                            )
                        )

    def test_auto_target_remove_fails_when_no_client_cli_is_detected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            project_dir = temp_root / "project"
            project_dir.mkdir(parents=True)
            env = _isolated_qiongli_env(temp_root)

            with mock.patch.dict(os.environ, env, clear=True):
                with mock.patch("qiongli.universal_installer.shutil.which", return_value=None):
                    with self.assertRaisesRegex(ValueError, "--target auto"):
                        remove(RemoveOptions(project_dir=project_dir, target="auto"))

    def test_same_version_install_reports_current_and_source_versions(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            project_dir = temp_root / "project"
            project_dir.mkdir(parents=True)
            codex_home = temp_root / "codex-home"
            existing_skill = codex_home / "skills" / "qiongli-workflow"
            existing_skill.mkdir(parents=True)
            source_version = (RepoLayout(REPO_ROOT).workflow / "VERSION").read_text(encoding="utf-8").strip()
            (existing_skill / "SKILL.md").write_text(
                "---\nname: qiongli-workflow\ndescription: current\n---\n",
                encoding="utf-8",
            )
            (existing_skill / "VERSION").write_text(f"{source_version}\n", encoding="utf-8")

            env = _isolated_qiongli_env(temp_root)
            env["CODEX_HOME"] = str(codex_home)
            env["QIONGLI_CODEX_MARKETPLACE_PATH"] = str(temp_root / ".agents" / "plugins" / "marketplace.json")
            env["PATH"] = ""

            stdout = io.StringIO()
            with mock.patch.dict(os.environ, env, clear=True):
                with mock.patch(
                    "qiongli.install_discovery.shutil.which",
                    return_value="/usr/local/bin/codex",
                ), mock.patch(
                    "qiongli.install_discovery.subprocess.run",
                    side_effect=AssertionError("activation should not be checked during install version detection"),
                ), contextlib.redirect_stdout(stdout):
                    result = install(
                        InstallOptions(
                            repo_root=REPO_ROOT,
                            project_dir=project_dir,
                            target="codex",
                            profile="partial",
                        )
                    )

            self.assertEqual(result, 0)
            rendered = stdout.getvalue()
            self.assertIn("== Detected Versions ==", rendered)
            self.assertIn(f"source:      {source_version}", rendered)
            self.assertIn(f"codex       {source_version}", rendered)
            self.assertIn(f"current {source_version}; source {source_version}; already installed", rendered)

    def test_detected_versions_reports_existing_plugin_surface_version(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            project_dir = temp_root / "project"
            project_dir.mkdir(parents=True)
            codex_home = temp_root / "codex-home"
            marketplace = temp_root / ".agents" / "plugins" / "marketplace.json"
            plugin_root = temp_root / "plugins" / "qiongli"
            (plugin_root / ".codex-plugin").mkdir(parents=True)
            (plugin_root / ".codex-plugin" / "plugin.json").write_text(
                json.dumps({"name": "qiongli", "version": "9.9.9"}),
                encoding="utf-8",
            )
            (plugin_root / ".qiongli-managed.json").write_text(
                json.dumps(
                    {
                        "managed_by": "qiongli-cli",
                        "plugin": "qiongli",
                        "surface": "plugin",
                        "version": "9.9.9",
                    }
                ),
                encoding="utf-8",
            )

            env = _isolated_qiongli_env(temp_root)
            env["CODEX_HOME"] = str(codex_home)
            env["QIONGLI_CODEX_MARKETPLACE_PATH"] = str(marketplace)
            env["PATH"] = ""

            stdout = io.StringIO()
            with mock.patch.dict(os.environ, env, clear=True):
                with contextlib.redirect_stdout(stdout):
                    result = install(
                        InstallOptions(
                            repo_root=REPO_ROOT,
                            project_dir=project_dir,
                            target="codex",
                            profile="full",
                            surface="plugin",
                            install_cli=False,
                            doctor=False,
                            dry_run=True,
                        )
                    )

            self.assertEqual(result, 0)
            rendered = stdout.getvalue()
            self.assertIn("== Detected Versions ==", rendered)
            self.assertIn("codex       plugin 9.9.9", rendered)
            self.assertNotIn("codex       not installed", rendered)

    def test_existing_managed_skill_auto_updates_without_overwrite(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            project_dir = temp_root / "project"
            project_dir.mkdir(parents=True)
            codex_home = temp_root / "codex-home"
            existing_skill = codex_home / "skills" / "qiongli-workflow"
            existing_skill.mkdir(parents=True)
            (existing_skill / "SKILL.md").write_text(
                "---\nname: qiongli-workflow\ndescription: legacy\n---\n",
                encoding="utf-8",
            )
            (existing_skill / "VERSION").write_text("v0.4.0-beta.14\n", encoding="utf-8")
            (existing_skill / "legacy.txt").write_text("old", encoding="utf-8")

            env = _isolated_qiongli_env(temp_root)
            env["CODEX_HOME"] = str(codex_home)
            env["PATH"] = ""

            with mock.patch.dict(os.environ, env, clear=True):
                result = install(
                    InstallOptions(
                        repo_root=REPO_ROOT,
                        project_dir=project_dir,
                        target="codex",
                        profile="partial",
                    )
                )

            self.assertEqual(result, 0)
            self.assertEqual(
                (existing_skill / "VERSION").read_text(encoding="utf-8").strip(),
                (RepoLayout(REPO_ROOT).workflow / "VERSION").read_text(encoding="utf-8").strip(),
            )
            self.assertFalse((existing_skill / "legacy.txt").exists())
            self.assertTrue((existing_skill / "skills-core.md").exists())

    def test_existing_versionless_managed_skill_auto_updates_without_overwrite(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            project_dir = temp_root / "project"
            project_dir.mkdir(parents=True)
            codex_home = temp_root / "codex-home"
            existing_skill = codex_home / "skills" / "qiongli-workflow"
            existing_skill.mkdir(parents=True)
            source_version = (RepoLayout(REPO_ROOT).workflow / "VERSION").read_text(encoding="utf-8").strip()
            (existing_skill / "SKILL.md").write_text(
                "---\nname: qiongli-workflow\ndescription: legacy without version\n---\n",
                encoding="utf-8",
            )
            (existing_skill / "legacy.txt").write_text("old", encoding="utf-8")

            env = _isolated_qiongli_env(temp_root)
            env["CODEX_HOME"] = str(codex_home)
            env["PATH"] = ""

            stdout = io.StringIO()
            with mock.patch.dict(os.environ, env, clear=True):
                with contextlib.redirect_stdout(stdout):
                    result = install(
                        InstallOptions(
                            repo_root=REPO_ROOT,
                            project_dir=project_dir,
                            target="codex",
                            profile="partial",
                        )
                    )

            self.assertEqual(result, 0)
            self.assertEqual(
                (existing_skill / "VERSION").read_text(encoding="utf-8").strip(),
                source_version,
            )
            self.assertFalse((existing_skill / "legacy.txt").exists())
            self.assertTrue((existing_skill / "skills-core.md").exists())
            self.assertIn(
                f"current unknown; source {source_version}; updated unknown -> {source_version}",
                stdout.getvalue(),
            )

    def test_install_removes_legacy_global_skill_residues(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            project_dir = temp_root / "project"
            project_dir.mkdir(parents=True)
            codex_home = temp_root / "codex-home"
            legacy_skill = codex_home / "skills" / "research-paper-workflow"
            legacy_skill.mkdir(parents=True)
            (legacy_skill / "SKILL.md").write_text(
                "---\nname: research-paper-workflow\ndescription: legacy\n---\n",
                encoding="utf-8",
            )

            env = _isolated_qiongli_env(temp_root)
            env["CODEX_HOME"] = str(codex_home)
            env["PATH"] = ""

            stdout = io.StringIO()
            with mock.patch.dict(os.environ, env, clear=True):
                with contextlib.redirect_stdout(stdout):
                    result = install(
                        InstallOptions(
                            repo_root=REPO_ROOT,
                            project_dir=project_dir,
                            target="codex",
                            profile="partial",
                        )
                    )

            self.assertEqual(result, 0)
            rendered = stdout.getvalue()
            self.assertIn("Legacy Install Cleanup", rendered)
            self.assertIn("codex: research-paper-workflow", rendered)
            self.assertIn(str(legacy_skill), rendered)
            self.assertFalse(legacy_skill.exists())

    def test_install_keeps_unmanaged_legacy_named_global_dir(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            project_dir = temp_root / "project"
            project_dir.mkdir(parents=True)
            codex_home = temp_root / "codex-home"
            legacy_named_dir = codex_home / "skills" / "research-paper-workflow"
            legacy_named_dir.mkdir(parents=True)
            (legacy_named_dir / "notes.txt").write_text("user data", encoding="utf-8")

            env = _isolated_qiongli_env(temp_root)
            env["CODEX_HOME"] = str(codex_home)
            env["PATH"] = ""

            stdout = io.StringIO()
            with mock.patch.dict(os.environ, env, clear=True):
                with contextlib.redirect_stdout(stdout):
                    result = install(
                        InstallOptions(
                            repo_root=REPO_ROOT,
                            project_dir=project_dir,
                            target="codex",
                            profile="partial",
                        )
                    )

            self.assertEqual(result, 0)
            self.assertIn("unmanaged legacy-named path", stdout.getvalue())
            self.assertTrue(legacy_named_dir.exists())

    def test_existing_unmanaged_cli_requires_overwrite(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            project_dir = temp_root / "project"
            project_dir.mkdir(parents=True)
            cli_dir = temp_root / "bin"
            cli_dir.mkdir(parents=True)
            existing_cli = cli_dir / "qiongli"
            existing_cli.write_text("#!/usr/bin/env bash\necho custom\n", encoding="utf-8")
            codex_home = temp_root / "codex-home"
            claude_home = temp_root / "claude-home"
            gemini_home = temp_root / "gemini-home"
            antigravity_home = temp_root / "antigravity-home"

            env = _isolated_qiongli_env(temp_root)
            env["CODEX_HOME"] = str(codex_home)
            env["CLAUDE_CODE_HOME"] = str(claude_home)
            env["GEMINI_HOME"] = str(gemini_home)
            env["ANTIGRAVITY_HOME"] = str(antigravity_home)
            env["PATH"] = ""

            with mock.patch.dict(os.environ, env, clear=True):
                result = install(
                    InstallOptions(
                        repo_root=REPO_ROOT,
                        project_dir=project_dir,
                        target="codex",
                        profile="full",
                        cli_dir=cli_dir,
                        doctor=False,
                    )
                )

            self.assertEqual(result, 0)
            self.assertEqual(existing_cli.read_text(encoding="utf-8"), "#!/usr/bin/env bash\necho custom\n")

    def test_project_only_parts_skip_global_skill_install(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            project_dir = temp_root / "project"
            project_dir.mkdir(parents=True)
            codex_home = temp_root / "codex-home"
            claude_home = temp_root / "claude-home"
            gemini_home = temp_root / "gemini-home"
            antigravity_home = temp_root / "antigravity-home"
            hermes_home = temp_root / "hermes-home"

            env = _isolated_qiongli_env(temp_root)
            env["CODEX_HOME"] = str(codex_home)
            env["CLAUDE_CODE_HOME"] = str(claude_home)
            env["GEMINI_HOME"] = str(gemini_home)
            env["ANTIGRAVITY_HOME"] = str(antigravity_home)
            env["HERMES_HOME"] = str(hermes_home)
            env["PATH"] = ""

            with mock.patch.dict(os.environ, env, clear=True):
                result = install(
                    InstallOptions(
                        repo_root=REPO_ROOT,
                        project_dir=project_dir,
                        target="all",
                        parts=("project",),
                    )
                )

            self.assertEqual(result, 0)
            self.assertFalse((codex_home / "skills" / "qiongli-workflow" / "SKILL.md").exists())
            self.assertFalse((claude_home / "skills" / "qiongli-workflow" / "SKILL.md").exists())
            self.assertFalse((gemini_home / "skills" / "qiongli-workflow" / "SKILL.md").exists())
            # Project parts now only installs .env
            self.assertTrue((project_dir / ".env").exists())
            # Workflows and CLAUDE.md are no longer installed project-locally
            self.assertFalse((project_dir / ".agent" / "workflows" / "proofread.md").exists())
            self.assertFalse((project_dir / "CLAUDE.md").exists())
            self.assertFalse((project_dir / ".gemini" / "qiongli.md").exists())

    def test_partial_profile_installs_global_skills_with_bundled_workflows(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            project_dir = temp_root / "project"
            project_dir.mkdir(parents=True)
            codex_home = temp_root / "codex-home"
            claude_home = temp_root / "claude-home"
            gemini_home = temp_root / "gemini-home"
            antigravity_home = temp_root / "antigravity-home"
            hermes_home = temp_root / "hermes-home"

            env = _isolated_qiongli_env(temp_root)
            env["CODEX_HOME"] = str(codex_home)
            env["CLAUDE_CODE_HOME"] = str(claude_home)
            env["GEMINI_HOME"] = str(gemini_home)
            env["ANTIGRAVITY_HOME"] = str(antigravity_home)
            env["HERMES_HOME"] = str(hermes_home)
            env["PATH"] = ""

            with mock.patch.dict(os.environ, env, clear=True):
                result = install(
                    InstallOptions(
                        repo_root=REPO_ROOT,
                        project_dir=project_dir,
                        profile="partial",
                    )
                )

            self.assertEqual(result, 0)
            # Global skills installed for all clients
            self.assertTrue((codex_home / "skills" / "qiongli-workflow" / "SKILL.md").exists())
            self.assertTrue((claude_home / "skills" / "qiongli-workflow" / "SKILL.md").exists())
            self.assertFalse((gemini_home / "skills" / "qiongli-workflow" / "SKILL.md").exists())
            self.assertTrue((antigravity_home / "skills" / "qiongli-workflow" / "SKILL.md").exists())
            self.assertTrue((hermes_home / "skills" / "qiongli-workflow" / "SKILL.md").exists())
            # Workflows bundled inside each global skill directory
            self.assertTrue((claude_home / "skills" / "qiongli-workflow" / "workflows" / "paper.md").exists())
            self.assertFalse((gemini_home / "skills" / "qiongli-workflow" / "workflows" / "lit-review.md").exists())
            self.assertTrue((antigravity_home / "skills" / "qiongli-workflow" / "workflows" / "paper.md").exists())
            self.assertTrue((hermes_home / "skills" / "qiongli-workflow" / "workflows" / "paper.md").exists())
            # Synced bundled assets present in global skill directories
            self.assertTrue((claude_home / "skills" / "qiongli-workflow" / "skills-core.md").exists())
            self.assertTrue((claude_home / "skills" / "qiongli-workflow" / "skills" / "A_framing").is_dir())
            self.assertTrue((claude_home / "skills" / "qiongli-workflow" / "templates" / "manuscript-outline.md").exists())
            self.assertTrue((claude_home / "skills" / "qiongli-workflow" / "standards" / "research-workflow-contract.yaml").exists())
            self.assertTrue((claude_home / "skills" / "qiongli-workflow" / "roles" / "pi.yaml").exists())
            # No project-local files
            self.assertFalse((project_dir / ".agent" / "workflows" / "proofread.md").exists())
            self.assertFalse((project_dir / ".gemini" / "qiongli.md").exists())
            self.assertFalse((project_dir / ".agents" / "skills" / "qiongli-workflow" / "SKILL.md").exists())
            self.assertFalse((project_dir / ".env").exists())
            self.assertFalse((temp_root / ".local" / "bin" / "qiongli").exists())

    def test_install_materializes_requested_subject(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            project_dir = temp_root / "project"
            project_dir.mkdir(parents=True)
            codex_home = temp_root / "codex-home"
            env = _isolated_qiongli_env(temp_root)
            env["CODEX_HOME"] = str(codex_home)
            env["PATH"] = ""

            with mock.patch.dict(os.environ, env, clear=True):
                result = install(
                    InstallOptions(
                        repo_root=REPO_ROOT,
                        project_dir=project_dir,
                        target="codex",
                        profile="partial",
                        subject="economics",
                    )
                )

            self.assertEqual(result, 0)
            skill_dir = codex_home / "skills" / "qiongli-workflow"
            self.assertEqual((skill_dir / "SUBJECT").read_text(encoding="utf-8").strip(), "economics")
            manifest = json.loads((skill_dir / "SUBJECT_MANIFEST.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["coverage"], "complete")
            self.assertTrue((skill_dir / "skills" / "domain-profiles" / "economics.yaml").exists())
            self.assertTrue((skill_dir / "skills" / "domain-profiles" / "cs-ai.yaml").exists())
            economics_profile = yaml.safe_load(
                (skill_dir / "skills" / "domain-profiles" / "economics.yaml").read_text(encoding="utf-8")
            )
            did = economics_profile["method_templates"][0]
            self.assertIn("canonical_references", did)
            self.assertIn("gate_relevance", did)
            self.assertIn("diagnostic_artifacts", did)
            self.assertIn("failure_triggers", did)
            self.assertTrue((skill_dir / "skills" / "F_writing" / "manuscript-architect.md").exists())
            self.assertIn(
                "Economics Overlay",
                (skill_dir / "skills" / "F_writing" / "manuscript-architect.md").read_text(encoding="utf-8"),
            )

    def test_default_install_describes_adaptive_core_subject(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            project_dir = temp_root / "project"
            project_dir.mkdir(parents=True)
            env = _isolated_qiongli_env(temp_root)
            env["PATH"] = ""

            stdout = io.StringIO()
            with mock.patch.dict(os.environ, env, clear=True):
                with contextlib.redirect_stdout(stdout):
                    result = install(
                        InstallOptions(
                            repo_root=REPO_ROOT,
                            project_dir=project_dir,
                            target="codex",
                            profile="partial",
                            dry_run=True,
                        )
                    )

        self.assertEqual(result, 0)
        rendered = stdout.getvalue()
        self.assertIn("subject: core (adaptive; active_subject defaults to auto)", rendered)

    def test_install_materializes_finance_subject_with_enhanced_method_pack(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            project_dir = temp_root / "project"
            project_dir.mkdir(parents=True)
            codex_home = temp_root / "codex-home"
            env = _isolated_qiongli_env(temp_root)
            env["CODEX_HOME"] = str(codex_home)
            env["PATH"] = ""

            with mock.patch.dict(os.environ, env, clear=True):
                result = install(
                    InstallOptions(
                        repo_root=REPO_ROOT,
                        project_dir=project_dir,
                        target="codex",
                        profile="partial",
                        subject="finance",
                        coverage="focused",
                    )
                )

            self.assertEqual(result, 0)
            skill_dir = codex_home / "skills" / "qiongli-workflow"
            manifest = json.loads((skill_dir / "SUBJECT_MANIFEST.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["subject"], "finance")
            self.assertEqual(manifest["coverage"], "focused")
            finance_profile = yaml.safe_load(
                (skill_dir / "skills" / "domain-profiles" / "finance.yaml").read_text(encoding="utf-8")
            )
            event_study = next(
                item for item in finance_profile["method_templates"] if item["name"] == "Event Study"
            )
            self.assertIn("canonical_references", event_study)
            self.assertIn("gate_relevance", event_study)
            self.assertIn("diagnostic_artifacts", event_study)
            self.assertIn("failure_triggers", event_study)

    def test_install_can_materialize_focused_subject_coverage(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            project_dir = temp_root / "project"
            project_dir.mkdir(parents=True)
            codex_home = temp_root / "codex-home"
            env = _isolated_qiongli_env(temp_root)
            env["CODEX_HOME"] = str(codex_home)
            env["PATH"] = ""

            with mock.patch.dict(os.environ, env, clear=True):
                result = install(
                    InstallOptions(
                        repo_root=REPO_ROOT,
                        project_dir=project_dir,
                        target="codex",
                        profile="partial",
                        subject="economics",
                        coverage="focused",
                    )
                )

            self.assertEqual(result, 0)
            skill_dir = codex_home / "skills" / "qiongli-workflow"
            manifest = json.loads((skill_dir / "SUBJECT_MANIFEST.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["coverage"], "focused")
            self.assertTrue((skill_dir / "skills" / "domain-profiles" / "economics.yaml").exists())
            self.assertFalse((skill_dir / "skills" / "domain-profiles" / "cs-ai.yaml").exists())

    def test_install_warns_when_switching_from_subject_to_core(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            project_dir = temp_root / "project"
            project_dir.mkdir(parents=True)
            codex_home = temp_root / "codex-home"
            existing_skill = codex_home / "skills" / "qiongli-workflow"
            existing_skill.mkdir(parents=True)
            source_version = (RepoLayout(REPO_ROOT).workflow / "VERSION").read_text(encoding="utf-8").strip()
            (existing_skill / "SKILL.md").write_text(
                "---\nname: qiongli\ndescription: old\n---\n",
                encoding="utf-8",
            )
            (existing_skill / "VERSION").write_text(f"{source_version}\n", encoding="utf-8")
            (existing_skill / "SUBJECT").write_text("economics\n", encoding="utf-8")
            (existing_skill / "SUBJECT_MANIFEST.json").write_text(
                json.dumps({"subject": "economics", "coverage": "focused", "flavor": "full", "layers": ["core", "economics"]}),
                encoding="utf-8",
            )
            env = _isolated_qiongli_env(temp_root)
            env["CODEX_HOME"] = str(codex_home)
            env["PATH"] = ""
            stdout = io.StringIO()

            with mock.patch.dict(os.environ, env, clear=True), contextlib.redirect_stdout(stdout):
                result = install(
                    InstallOptions(
                        repo_root=REPO_ROOT,
                        project_dir=project_dir,
                        target="codex",
                        profile="partial",
                        subject="core",
                    )
                )

            self.assertEqual(result, 0)
            self.assertIn("Changing active subject from economics to core", stdout.getvalue())

    def test_full_profile_allows_explicit_no_cli(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            project_dir = temp_root / "project"
            project_dir.mkdir(parents=True)
            codex_home = temp_root / "codex-home"
            claude_home = temp_root / "claude-home"
            gemini_home = temp_root / "gemini-home"
            antigravity_home = temp_root / "antigravity-home"
            hermes_home = temp_root / "hermes-home"
            env = _isolated_qiongli_env(temp_root)
            env["CODEX_HOME"] = str(codex_home)
            env["CLAUDE_CODE_HOME"] = str(claude_home)
            env["GEMINI_HOME"] = str(gemini_home)
            env["ANTIGRAVITY_HOME"] = str(antigravity_home)
            env["HERMES_HOME"] = str(hermes_home)
            env["PATH"] = ""

            cli_dir = temp_root / "bin"
            with mock.patch.dict(os.environ, env, clear=True):
                result = install(
                    InstallOptions(
                        repo_root=REPO_ROOT,
                        project_dir=project_dir,
                        profile="full",
                        install_cli=False,
                        doctor=False,
                        cli_dir=cli_dir,
                    )
                )

            self.assertEqual(result, 0)
            self.assertFalse((cli_dir / "qiongli").exists())

    def test_full_profile_registers_codex_mcp_config(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            project_dir = temp_root / "project"
            project_dir.mkdir(parents=True)
            codex_home = temp_root / "codex-home"
            claude_home = temp_root / "claude-home"
            antigravity_home = temp_root / "antigravity-home"
            hermes_home = temp_root / "hermes-home"
            env = _isolated_qiongli_env(temp_root)
            env["CODEX_HOME"] = str(codex_home)
            env["CLAUDE_CODE_HOME"] = str(claude_home)
            env["ANTIGRAVITY_HOME"] = str(antigravity_home)
            env["HERMES_HOME"] = str(hermes_home)
            env["PATH"] = ""

            with mock.patch.dict(os.environ, env, clear=True):
                result = install(
                    InstallOptions(
                        repo_root=REPO_ROOT,
                        project_dir=project_dir,
                        target="codex",
                        profile="full",
                        install_cli=False,
                        doctor=False,
                    )
                )

            self.assertEqual(result, 0)
            rendered = (codex_home / "config.toml").read_text(encoding="utf-8")
            self.assertIn("# BEGIN QIONGLI MANAGED MCP", rendered)
            self.assertIn("[mcp_servers.qiongli]", rendered)
            self.assertIn('command = "qiongli"', rendered)

    def test_full_profile_registers_claude_code_mcp_config(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            project_dir = temp_root / "project"
            project_dir.mkdir(parents=True)
            claude_home = temp_root / ".claude"
            env = _isolated_qiongli_env(temp_root)
            env["HOME"] = str(temp_root)
            env["CLAUDE_CODE_HOME"] = str(claude_home)
            env["PATH"] = ""

            with mock.patch.dict(os.environ, env, clear=True):
                result = install(
                    InstallOptions(
                        repo_root=REPO_ROOT,
                        project_dir=project_dir,
                        target="claude",
                        profile="full",
                        install_cli=False,
                        doctor=False,
                    )
                )

            self.assertEqual(result, 0)
            rendered = json.loads((temp_root / ".claude.json").read_text(encoding="utf-8"))
            self.assertEqual(rendered["mcpServers"]["qiongli"]["type"], "stdio")
            self.assertEqual(rendered["mcpServers"]["qiongli"]["command"], "qiongli")
            self.assertEqual(
                rendered["mcpServers"]["qiongli"]["args"],
                ["mcp", "serve", "--transport", "stdio"],
            )
            self.assertFalse((temp_root / ".codex" / "config.toml").exists())

    def test_full_profile_all_target_registers_antigravity_and_hermes_mcp_configs(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            project_dir = temp_root / "project"
            project_dir.mkdir(parents=True)
            codex_home = temp_root / "codex-home"
            claude_home = temp_root / ".claude"
            antigravity_home = temp_root / "antigravity-home"
            hermes_home = temp_root / "hermes-home"
            env = _isolated_qiongli_env(temp_root)
            env["HOME"] = str(temp_root)
            env["CODEX_HOME"] = str(codex_home)
            env["CLAUDE_CODE_HOME"] = str(claude_home)
            env["ANTIGRAVITY_HOME"] = str(antigravity_home)
            env["ANTIGRAVITY_CONFIG_PATH"] = str(
                temp_root / ".gemini" / "config" / "mcp_config.json"
            )
            env["HERMES_HOME"] = str(hermes_home)
            env["PATH"] = ""

            with mock.patch.dict(os.environ, env, clear=True):
                result = install(
                    InstallOptions(
                        repo_root=REPO_ROOT,
                        project_dir=project_dir,
                        target="all",
                        profile="full",
                        install_cli=False,
                        doctor=False,
                    )
                )

            antigravity_config = json.loads(
                (temp_root / ".gemini" / "config" / "mcp_config.json").read_text(encoding="utf-8")
            )
            hermes_config = json.loads((hermes_home / "settings.json").read_text(encoding="utf-8"))

            self.assertEqual(result, 0)
            self.assertTrue((codex_home / "config.toml").exists())
            self.assertTrue((temp_root / ".claude.json").exists())
            self.assertEqual(antigravity_config["mcpServers"]["qiongli"]["command"], "qiongli")
            self.assertEqual(hermes_config["mcpServers"]["qiongli"]["command"], "qiongli")
            self.assertEqual(
                antigravity_config["mcpServers"]["qiongli"]["args"],
                ["mcp", "serve", "--transport", "stdio"],
            )
            self.assertEqual(
                hermes_config["mcpServers"]["qiongli"]["args"],
                ["mcp", "serve", "--transport", "stdio"],
            )

    def test_plugin_surface_installs_codex_plugin_without_global_skill_or_codex_mcp_config(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            project_dir = temp_root / "project"
            project_dir.mkdir(parents=True)
            codex_home = temp_root / "codex-home"
            marketplace = temp_root / "agents" / "marketplace.json"
            env = _isolated_qiongli_env(temp_root)
            env["CODEX_HOME"] = str(codex_home)
            env["QIONGLI_CODEX_MARKETPLACE_PATH"] = str(marketplace)
            env["PATH"] = ""

            stdout = io.StringIO()
            with mock.patch.dict(os.environ, env, clear=True), contextlib.redirect_stdout(stdout):
                result = install(
                    InstallOptions(
                        repo_root=REPO_ROOT,
                        project_dir=project_dir,
                        target="codex",
                        profile="full",
                        surface="plugin",
                        install_cli=False,
                        doctor=False,
                    )
                )

            plugin_root = marketplace.parent / "plugins" / "qiongli"
            self.assertEqual(result, 0)
            self.assertIn("== Local Plugin ==", stdout.getvalue())
            self.assertTrue((plugin_root / ".codex-plugin" / "plugin.json").is_file())
            self.assertTrue((plugin_root / ".mcp.json").is_file())
            self.assertFalse((codex_home / "skills" / "qiongli-workflow" / "SKILL.md").exists())
            self.assertFalse((codex_home / "config.toml").exists())

    def test_plugin_surface_activates_codex_personal_plugin_when_cli_is_available(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            project_dir = temp_root / "project"
            project_dir.mkdir(parents=True)
            codex_home = temp_root / "codex-home"
            marketplace = temp_root / ".agents" / "plugins" / "marketplace.json"
            env = _isolated_qiongli_env(temp_root)
            env["HOME"] = str(temp_root)
            env["CODEX_HOME"] = str(codex_home)
            env["QIONGLI_CODEX_MARKETPLACE_PATH"] = str(marketplace)

            completed = mock.Mock(returncode=0, stdout='{"status":"installed"}\n')
            with (
                mock.patch.dict(os.environ, env, clear=True),
                mock.patch("qiongli.universal_installer.shutil.which", return_value="/usr/local/bin/codex"),
                mock.patch("qiongli.universal_installer.subprocess.run", return_value=completed) as run_mock,
            ):
                result = install(
                    InstallOptions(
                        repo_root=REPO_ROOT,
                        project_dir=project_dir,
                        target="codex",
                        profile="full",
                        surface="plugin",
                        install_cli=False,
                        doctor=False,
                    )
                )

            plugin_root = temp_root / "plugins" / "qiongli"
            self.assertEqual(result, 0)
            self.assertTrue((plugin_root / ".codex-plugin" / "plugin.json").is_file())
            self.assertEqual(
                json.loads(marketplace.read_text(encoding="utf-8"))["plugins"][0]["source"],
                {"source": "local", "path": "./plugins/qiongli"},
            )
            run_mock.assert_called_once_with(
                ["/usr/local/bin/codex", "plugin", "add", "qiongli@personal", "--json"],
                stdout=-1,
                stderr=-2,
                text=True,
                check=False,
            )

    def test_plugin_surface_activates_claude_plugin_when_cli_is_available(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            project_dir = temp_root / "project"
            project_dir.mkdir(parents=True)
            marketplace_root = temp_root / ".qiongli" / "plugins" / "claude-code"
            env = _isolated_qiongli_env(temp_root)
            env["HOME"] = str(temp_root)
            env["CLAUDE_CODE_HOME"] = str(temp_root / ".claude")
            env["QIONGLI_CLAUDE_PLUGIN_PARENT"] = str(marketplace_root)

            completed = mock.Mock(returncode=0, stdout="ok\n")

            def fake_which(name: str) -> str | None:
                return "/usr/local/bin/claude" if name == "claude" else None

            with (
                mock.patch.dict(os.environ, env, clear=True),
                mock.patch("qiongli.universal_installer.shutil.which", side_effect=fake_which),
                mock.patch("qiongli.universal_installer.subprocess.run", return_value=completed) as run_mock,
            ):
                result = install(
                    InstallOptions(
                        repo_root=REPO_ROOT,
                        project_dir=project_dir,
                        target="claude",
                        profile="full",
                        surface="plugin",
                        install_cli=False,
                        doctor=False,
                    )
                )

            plugin_root = marketplace_root / "plugins" / "qiongli"
            self.assertEqual(result, 0)
            self.assertTrue((plugin_root / ".claude-plugin" / "plugin.json").is_file())
            commands = [call.args[0] for call in run_mock.call_args_list]
            self.assertIn(
                ["/usr/local/bin/claude", "plugin", "marketplace", "add", str(marketplace_root), "--scope", "user"],
                commands,
            )
            self.assertIn(
                ["/usr/local/bin/claude", "plugin", "install", "qiongli@qiongli-local", "--scope", "user"],
                commands,
            )

    def test_plugin_surface_activates_antigravity_plugin_when_cli_is_available(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            project_dir = temp_root / "project"
            project_dir.mkdir(parents=True)
            antigravity_plugin_parent = temp_root / ".qiongli" / "plugins" / "antigravity"
            env = _isolated_qiongli_env(temp_root)
            env["HOME"] = str(temp_root)
            env["QIONGLI_ANTIGRAVITY_PLUGIN_PARENT"] = str(antigravity_plugin_parent)

            completed = mock.Mock(returncode=0, stdout="installed\n")

            def fake_which(name: str) -> str | None:
                return "/usr/local/bin/antigravity" if name == "antigravity" else None

            with (
                mock.patch.dict(os.environ, env, clear=True),
                mock.patch("qiongli.universal_installer.shutil.which", side_effect=fake_which),
                mock.patch("qiongli.universal_installer.subprocess.run", return_value=completed) as run_mock,
            ):
                result = install(
                    InstallOptions(
                        repo_root=REPO_ROOT,
                        project_dir=project_dir,
                        target="antigravity",
                        parts=("plugin",),
                        install_cli=False,
                        doctor=False,
                    )
                )

            plugin_root = antigravity_plugin_parent / "qiongli"
            self.assertEqual(result, 0)
            self.assertTrue((plugin_root / "plugin.json").is_file())
            run_mock.assert_called_once_with(
                ["/usr/local/bin/antigravity", "plugin", "install", str(plugin_root)],
                stdout=-1,
                stderr=-2,
                text=True,
                check=False,
            )

    def test_both_surface_installs_codex_plugin_and_global_skill(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            project_dir = temp_root / "project"
            project_dir.mkdir(parents=True)
            codex_home = temp_root / "codex-home"
            marketplace = temp_root / "agents" / "marketplace.json"
            env = _isolated_qiongli_env(temp_root)
            env["CODEX_HOME"] = str(codex_home)
            env["QIONGLI_CODEX_MARKETPLACE_PATH"] = str(marketplace)
            env["PATH"] = ""

            with mock.patch.dict(os.environ, env, clear=True):
                result = install(
                    InstallOptions(
                        repo_root=REPO_ROOT,
                        project_dir=project_dir,
                        target="codex",
                        profile="partial",
                        surface="both",
                    )
                )

            plugin_root = marketplace.parent / "plugins" / "qiongli"
            self.assertEqual(result, 0)
            self.assertTrue((plugin_root / ".codex-plugin" / "plugin.json").is_file())
            self.assertTrue((codex_home / "skills" / "qiongli-workflow" / "SKILL.md").is_file())

    def test_plugin_surface_target_all_installs_plugins_and_keeps_non_plugin_mcp_configs(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            project_dir = temp_root / "project"
            project_dir.mkdir(parents=True)
            codex_home = temp_root / "codex-home"
            claude_home = temp_root / ".claude"
            antigravity_home = temp_root / "antigravity-home"
            hermes_home = temp_root / "hermes-home"
            marketplace = temp_root / "agents" / "marketplace.json"
            claude_plugin_parent = temp_root / "claude-plugins"
            antigravity_plugin_parent = temp_root / "antigravity-plugins"
            env = _isolated_qiongli_env(temp_root)
            env["HOME"] = str(temp_root)
            env["CODEX_HOME"] = str(codex_home)
            env["CLAUDE_CODE_HOME"] = str(claude_home)
            env["ANTIGRAVITY_HOME"] = str(antigravity_home)
            env["HERMES_HOME"] = str(hermes_home)
            env["QIONGLI_CODEX_MARKETPLACE_PATH"] = str(marketplace)
            env["QIONGLI_CLAUDE_PLUGIN_PARENT"] = str(claude_plugin_parent)
            env["QIONGLI_ANTIGRAVITY_PLUGIN_PARENT"] = str(antigravity_plugin_parent)
            env["PATH"] = ""

            with mock.patch.dict(os.environ, env, clear=True):
                result = install(
                    InstallOptions(
                        repo_root=REPO_ROOT,
                        project_dir=project_dir,
                        target="all",
                        profile="full",
                        surface="plugin",
                        install_cli=False,
                        doctor=False,
                    )
                )

            codex_plugin_root = marketplace.parent / "plugins" / "qiongli"
            claude_plugin_root = claude_plugin_parent / "plugins" / "qiongli"
            antigravity_plugin_root = antigravity_plugin_parent / "qiongli"
            antigravity_plugin_config = json.loads(
                (antigravity_plugin_root / "mcp_config.json").read_text(encoding="utf-8")
            )
            hermes_config = json.loads((hermes_home / "settings.json").read_text(encoding="utf-8"))

            self.assertEqual(result, 0)
            self.assertTrue((codex_plugin_root / ".codex-plugin" / "plugin.json").is_file())
            self.assertTrue((claude_plugin_root / ".claude-plugin" / "plugin.json").is_file())
            self.assertTrue((antigravity_plugin_root / "plugin.json").is_file())
            self.assertFalse((codex_home / "config.toml").exists())
            self.assertFalse((temp_root / ".claude.json").exists())
            self.assertFalse((temp_root / ".gemini" / "config" / "mcp_config.json").exists())
            self.assertEqual(antigravity_plugin_config["mcpServers"]["qiongli"]["command"], "qiongli")
            self.assertEqual(hermes_config["mcpServers"]["qiongli"]["command"], "qiongli")

    def test_plugin_upgrade_cleanup_removes_legacy_skills_and_plugin_managed_mcp_only(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            project_dir = temp_root / "project"
            project_dir.mkdir(parents=True)
            codex_home = temp_root / "codex-home"
            claude_home = temp_root / ".claude"
            antigravity_home = temp_root / "antigravity-home"
            hermes_home = temp_root / "hermes-home"
            env = _isolated_qiongli_env(temp_root)
            env["HOME"] = str(temp_root)
            env["CODEX_HOME"] = str(codex_home)
            env["CLAUDE_CODE_HOME"] = str(claude_home)
            env["ANTIGRAVITY_HOME"] = str(antigravity_home)
            env["ANTIGRAVITY_CONFIG_PATH"] = str(
                temp_root / ".gemini" / "config" / "mcp_config.json"
            )
            env["HERMES_HOME"] = str(hermes_home)
            env["PATH"] = ""

            with mock.patch.dict(os.environ, env, clear=True):
                install(
                    InstallOptions(
                        repo_root=REPO_ROOT,
                        project_dir=project_dir,
                        target="all",
                        profile="full",
                        surface="skills",
                        install_cli=False,
                        doctor=False,
                    )
                )
                result = cleanup_legacy_surfaces_after_plugin_upgrade(
                    RemoveOptions(project_dir=project_dir, target="all")
                )

            self.assertGreaterEqual(result, 6)
            self.assertFalse((codex_home / "skills" / "qiongli-workflow").exists())
            self.assertFalse((claude_home / "skills" / "qiongli-workflow").exists())
            self.assertFalse((antigravity_home / "skills" / "qiongli-workflow").exists())
            self.assertFalse((hermes_home / "skills" / "qiongli-workflow").exists())
            self.assertFalse(any((claude_home / "commands").glob("*.md")))
            self.assertNotIn("qiongli", (codex_home / "config.toml").read_text(encoding="utf-8"))
            claude_config = json.loads((temp_root / ".claude.json").read_text(encoding="utf-8"))
            self.assertNotIn("qiongli", claude_config.get("mcpServers", {}))
            antigravity_config = json.loads(
                (temp_root / ".gemini" / "config" / "mcp_config.json").read_text(encoding="utf-8")
            )
            hermes_config = json.loads((hermes_home / "settings.json").read_text(encoding="utf-8"))
            self.assertNotIn("qiongli", antigravity_config.get("mcpServers", {}))
            self.assertEqual(hermes_config["mcpServers"]["qiongli"]["command"], "qiongli")

    def test_remove_plugin_surface_removes_local_plugin_without_global_skill(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            project_dir = temp_root / "project"
            project_dir.mkdir(parents=True)
            codex_home = temp_root / "codex-home"
            global_skill = codex_home / "skills" / "qiongli-workflow"
            global_skill.mkdir(parents=True)
            (global_skill / "SKILL.md").write_text(
                "---\nname: qiongli-workflow\ndescription: existing\n---\n",
                encoding="utf-8",
            )
            marketplace = temp_root / "agents" / "marketplace.json"
            env = _isolated_qiongli_env(temp_root)
            env["CODEX_HOME"] = str(codex_home)
            env["QIONGLI_CODEX_MARKETPLACE_PATH"] = str(marketplace)
            env["PATH"] = ""

            with mock.patch.dict(os.environ, env, clear=True):
                install(
                    InstallOptions(
                        repo_root=REPO_ROOT,
                        project_dir=project_dir,
                        target="codex",
                        profile="partial",
                        surface="plugin",
                    )
                )
                result = remove(
                    RemoveOptions(
                        project_dir=project_dir,
                        target="codex",
                        surface="plugin",
                    )
                )

            plugin_root = marketplace.parent / "plugins" / "qiongli"
            self.assertEqual(result, 0)
            self.assertTrue(marketplace.exists())
            marketplace_manifest = json.loads(marketplace.read_text(encoding="utf-8"))
            self.assertFalse(plugin_root.exists())
            self.assertTrue((global_skill / "SKILL.md").exists())
            self.assertNotIn("qiongli", [entry.get("name") for entry in marketplace_manifest["plugins"]])

    def test_remove_plugin_surface_clears_stale_codex_marketplace_entry(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            project_dir = temp_root / "project"
            project_dir.mkdir(parents=True)
            marketplace = temp_root / "agents" / "marketplace.json"
            marketplace.parent.mkdir(parents=True)
            marketplace.write_text(
                json.dumps(
                    {
                        "name": "personal",
                        "interface": {"displayName": "Personal"},
                        "plugins": [
                            {
                                "name": "qiongli",
                                "source": {"source": "local", "path": "./plugins/qiongli"},
                                "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
                                "category": "Education",
                                "metadata": {"managedBy": "qiongli-cli", "surface": "plugin"},
                            }
                        ],
                    }
                ),
                encoding="utf-8",
            )
            env = _isolated_qiongli_env(temp_root)
            env["CODEX_HOME"] = str(temp_root / "codex-home")
            env["QIONGLI_CODEX_MARKETPLACE_PATH"] = str(marketplace)
            env["PATH"] = ""

            with mock.patch.dict(os.environ, env, clear=True):
                result = remove(
                    RemoveOptions(
                        project_dir=project_dir,
                        target="codex",
                        surface="plugin",
                    )
                )

            marketplace_manifest = json.loads(marketplace.read_text(encoding="utf-8"))
            self.assertEqual(result, 0)
            self.assertEqual(marketplace_manifest["plugins"], [])

    def test_plugin_part_installs_codex_plugin_without_global_skill(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            project_dir = temp_root / "project"
            project_dir.mkdir(parents=True)
            codex_home = temp_root / "codex-home"
            marketplace = temp_root / "agents" / "marketplace.json"
            env = _isolated_qiongli_env(temp_root)
            env["CODEX_HOME"] = str(codex_home)
            env["QIONGLI_CODEX_MARKETPLACE_PATH"] = str(marketplace)
            env["PATH"] = ""

            with mock.patch.dict(os.environ, env, clear=True):
                result = install(
                    InstallOptions(
                        repo_root=REPO_ROOT,
                        project_dir=project_dir,
                        target="codex",
                        parts=("plugin",),
                    )
                )

            plugin_root = marketplace.parent / "plugins" / "qiongli"
            self.assertEqual(result, 0)
            self.assertTrue((plugin_root / ".codex-plugin" / "plugin.json").is_file())
            self.assertFalse((codex_home / "skills" / "qiongli-workflow" / "SKILL.md").exists())

    def test_invalid_surface_raises_value_error(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            project_dir = temp_root / "project"
            project_dir.mkdir(parents=True)
            env = _isolated_qiongli_env(temp_root)
            env["CODEX_HOME"] = str(temp_root / "codex-home")
            env["QIONGLI_CODEX_MARKETPLACE_PATH"] = str(temp_root / "agents" / "marketplace.json")
            env["PATH"] = ""

            with mock.patch.dict(os.environ, env, clear=True):
                with self.assertRaises(ValueError):
                    install(
                        InstallOptions(
                            repo_root=REPO_ROOT,
                            project_dir=project_dir,
                            target="codex",
                            surface="invalid",
                        )
                    )

    def test_mcp_part_only_registers_codex_mcp_without_global_skill(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            project_dir = temp_root / "project"
            project_dir.mkdir(parents=True)
            codex_home = temp_root / "codex-home"
            env = _isolated_qiongli_env(temp_root)
            env["CODEX_HOME"] = str(codex_home)
            env["PATH"] = ""

            with mock.patch.dict(os.environ, env, clear=True):
                result = install(
                    InstallOptions(
                        repo_root=REPO_ROOT,
                        project_dir=project_dir,
                        target="codex",
                        parts=("mcp",),
                    )
                )

            self.assertEqual(result, 0)
            self.assertTrue((codex_home / "config.toml").exists())
            self.assertFalse((codex_home / "skills" / "qiongli-workflow" / "SKILL.md").exists())

    def test_mcp_part_only_registers_claude_code_mcp_without_global_skill(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            project_dir = temp_root / "project"
            project_dir.mkdir(parents=True)
            claude_home = temp_root / ".claude"
            env = _isolated_qiongli_env(temp_root)
            env["HOME"] = str(temp_root)
            env["CLAUDE_CODE_HOME"] = str(claude_home)
            env["PATH"] = ""

            with mock.patch.dict(os.environ, env, clear=True):
                result = install(
                    InstallOptions(
                        repo_root=REPO_ROOT,
                        project_dir=project_dir,
                        target="claude",
                        parts=("mcp",),
                    )
                )

            self.assertEqual(result, 0)
            self.assertTrue((temp_root / ".claude.json").exists())
            self.assertFalse((claude_home / "skills" / "qiongli-workflow" / "SKILL.md").exists())

    def test_remove_mcp_part_removes_managed_codex_mcp_config(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            project_dir = temp_root / "project"
            project_dir.mkdir(parents=True)
            codex_home = temp_root / "codex-home"
            codex_home.mkdir(parents=True)
            config_path = codex_home / "config.toml"
            config_path.write_text(
                "# BEGIN QIONGLI MANAGED MCP\n"
                "[mcp_servers.qiongli]\n"
                'command = "qiongli"\n'
                'args = ["mcp", "serve", "--transport", "stdio"]\n'
                "# END QIONGLI MANAGED MCP\n",
                encoding="utf-8",
            )
            env = _isolated_qiongli_env(temp_root)
            env["CODEX_HOME"] = str(codex_home)

            with mock.patch.dict(os.environ, env, clear=True):
                result = remove(
                    RemoveOptions(
                        project_dir=project_dir,
                        target="codex",
                        parts=("mcp",),
                    )
                )

            self.assertEqual(result, 0)
            self.assertNotIn("QIONGLI MANAGED MCP", config_path.read_text(encoding="utf-8"))

    def test_remove_mcp_part_removes_managed_claude_code_mcp_config(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            project_dir = temp_root / "project"
            project_dir.mkdir(parents=True)
            claude_home = temp_root / ".claude"
            config_path = temp_root / ".claude.json"
            config_path.write_text(
                json.dumps(
                    {
                        "mcpServers": {
                            "qiongli": {
                                "type": "stdio",
                                "command": "qiongli",
                                "args": ["mcp", "serve", "--transport", "stdio"],
                            }
                        }
                    },
                    indent=2,
                )
                + "\n",
                encoding="utf-8",
            )
            env = _isolated_qiongli_env(temp_root)
            env["HOME"] = str(temp_root)
            env["CLAUDE_CODE_HOME"] = str(claude_home)

            with mock.patch.dict(os.environ, env, clear=True):
                result = remove(
                    RemoveOptions(
                        project_dir=project_dir,
                        target="claude",
                        parts=("mcp",),
                    )
                )

            self.assertEqual(result, 0)
            self.assertNotIn("qiongli", json.loads(config_path.read_text(encoding="utf-8"))["mcpServers"])


class CleanTests(unittest.TestCase):
    def test_clean_removes_stale_project_assets(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            project_dir = Path(tmp_dir) / "project"
            project_dir.mkdir(parents=True)
            # Create stale assets
            workflows_dir = project_dir / ".agent" / "workflows"
            workflows_dir.mkdir(parents=True)
            (workflows_dir / "paper.md").write_text("stale workflow")
            (workflows_dir / "lit-review.md").write_text("stale workflow")
            skill_dir = project_dir / ".agents" / "skills" / "qiongli-workflow"
            skill_dir.mkdir(parents=True)
            (skill_dir / "SKILL.md").write_text("stale skill")
            legacy_named_skill = project_dir / ".agents" / "skills" / "research-paper-workflow"
            legacy_named_skill.mkdir(parents=True)
            (legacy_named_skill / "SKILL.md").write_text("stale legacy skill")
            legacy_skill = project_dir / ".agent" / "skills" / "qiongli-workflow"
            legacy_skill.mkdir(parents=True)
            (legacy_skill / "SKILL.md").write_text("stale skill")
            legacy_agent_skill = project_dir / ".agent" / "skills" / "research-paper-workflow"
            legacy_agent_skill.mkdir(parents=True)
            (legacy_agent_skill / "SKILL.md").write_text("stale legacy skill")
            gemini_dir = project_dir / ".gemini"
            gemini_dir.mkdir(parents=True)
            (gemini_dir / "qiongli.md").write_text("stale quickstart")
            (gemini_dir / "agent-profiles.example.json").write_text("{}")
            (project_dir / "CLAUDE.qiongli.md").write_text("stale")
            # Write a template-looking CLAUDE.md
            (project_dir / "CLAUDE.md").write_text("# Qiongli\nQiongli Zhengche\nqiongli-workflow")

            result = clean(project_dir)
            self.assertEqual(result, 0)
            # All stale files removed
            self.assertFalse((workflows_dir / "paper.md").exists())
            self.assertFalse((workflows_dir / "lit-review.md").exists())
            self.assertFalse(skill_dir.exists())
            self.assertFalse(legacy_skill.exists())
            self.assertFalse(legacy_named_skill.exists())
            self.assertFalse(legacy_agent_skill.exists())
            self.assertFalse((gemini_dir / "qiongli.md").exists())
            self.assertFalse((gemini_dir / "agent-profiles.example.json").exists())
            self.assertFalse((project_dir / "CLAUDE.qiongli.md").exists())
            self.assertFalse((project_dir / "CLAUDE.md").exists())

    def test_clean_keeps_user_customized_claude_md(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            project_dir = Path(tmp_dir) / "project"
            project_dir.mkdir(parents=True)
            (project_dir / "CLAUDE.md").write_text("# My Custom Project Instructions\nCustom content")

            result = clean(project_dir)
            self.assertEqual(result, 0)
            # User-customized CLAUDE.md should be preserved
            self.assertTrue((project_dir / "CLAUDE.md").exists())

    def test_clean_dry_run_does_not_delete(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            project_dir = Path(tmp_dir) / "project"
            workflows_dir = project_dir / ".agent" / "workflows"
            workflows_dir.mkdir(parents=True)
            (workflows_dir / "paper.md").write_text("stale")

            result = clean(project_dir, dry_run=True)
            self.assertEqual(result, 0)
            # File should still exist after dry-run
            self.assertTrue((workflows_dir / "paper.md").exists())

    def test_clean_workflow_symlinks_removes_only_ours(self) -> None:
        """clean_workflow_symlinks removes only symlinks pointing to qiongli-workflow."""
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            claude_home = temp_root / "claude-home"
            commands_dir = claude_home / "commands"
            commands_dir.mkdir(parents=True)

            # Create a symlink pointing to qiongli-workflow (ours)
            skill_wf = claude_home / "skills" / "qiongli-workflow" / "workflows"
            skill_wf.mkdir(parents=True)
            (skill_wf / "paper.md").write_text("workflow content")
            our_link = commands_dir / "paper.md"
            our_link.symlink_to(skill_wf / "paper.md")

            # Create a user's own command (not a symlink)
            (commands_dir / "my-custom.md").write_text("user command")
            # Create a symlink pointing elsewhere (not ours)
            other_target = temp_root / "other-skill" / "workflows" / "deploy.md"
            other_target.parent.mkdir(parents=True)
            other_target.write_text("other workflow")
            other_link = commands_dir / "deploy.md"
            other_link.symlink_to(other_target)

            env = _isolated_qiongli_env(temp_root)
            env["CLAUDE_CODE_HOME"] = str(claude_home)
            env["GEMINI_HOME"] = str(temp_root / "gemini-home")
            with mock.patch.dict(os.environ, env, clear=True):
                from qiongli.universal_installer import clean_workflow_symlinks
                result = clean_workflow_symlinks()

            self.assertEqual(result, 0)
            # Our symlink removed
            self.assertFalse(our_link.exists())
            # User's own command preserved
            self.assertTrue((commands_dir / "my-custom.md").exists())
            # Other symlink preserved
            self.assertTrue(other_link.is_symlink())

    def test_clean_workflow_symlinks_removes_legacy_skill_links(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            claude_home = temp_root / "claude-home"
            commands_dir = claude_home / "commands"
            commands_dir.mkdir(parents=True)
            legacy_wf = claude_home / "skills" / "research-paper-workflow" / "workflows"
            legacy_wf.mkdir(parents=True)
            (legacy_wf / "paper.md").write_text("legacy workflow")
            legacy_link = commands_dir / "paper.md"
            legacy_link.symlink_to(legacy_wf / "paper.md")

            env = _isolated_qiongli_env(temp_root)
            env["CLAUDE_CODE_HOME"] = str(claude_home)
            env["GEMINI_HOME"] = str(temp_root / "gemini-home")
            with mock.patch.dict(os.environ, env, clear=True):
                from qiongli.universal_installer import clean_workflow_symlinks

                result = clean_workflow_symlinks()

            self.assertEqual(result, 0)
            self.assertFalse(legacy_link.exists())

    def test_clean_globals_removes_legacy_global_skill_dirs(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            codex_home = temp_root / "codex-home"
            legacy_skill = codex_home / "skills" / "research-paper-workflow"
            legacy_skill.mkdir(parents=True)
            (legacy_skill / "SKILL.md").write_text(
                "---\nname: research-paper-workflow\ndescription: legacy\n---\n",
                encoding="utf-8",
            )

            env = _isolated_qiongli_env(temp_root)
            env["CODEX_HOME"] = str(codex_home)
            env["CLAUDE_CODE_HOME"] = str(temp_root / "claude-home")
            env["GEMINI_HOME"] = str(temp_root / "gemini-home")
            env["ANTIGRAVITY_HOME"] = str(temp_root / "antigravity-home")
            with mock.patch.dict(os.environ, env, clear=True):
                result = clean_global_legacy_skills()

            self.assertEqual(result, 0)
            self.assertFalse(legacy_skill.exists())

    def test_remove_globals_removes_managed_skills_and_discovery(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            project_dir = temp_root / "project"
            project_dir.mkdir()
            codex_home = temp_root / "codex-home"
            claude_home = temp_root / "claude-home"
            gemini_home = temp_root / "gemini-home"
            antigravity_home = temp_root / "antigravity-home"
            hermes_home = temp_root / "hermes-home"

            for home in (codex_home, claude_home, gemini_home):
                skill_dir = home / "skills" / "qiongli-workflow"
                workflow_dir = skill_dir / "workflows"
                workflow_dir.mkdir(parents=True)
                (skill_dir / "SKILL.md").write_text("---\nname: qiongli\n---\n", encoding="utf-8")
                (skill_dir / "VERSION").write_text("v9.9.9\n", encoding="utf-8")
                (workflow_dir / "paper.md").write_text("workflow", encoding="utf-8")

            claude_commands = claude_home / "commands"
            claude_commands.mkdir(parents=True)
            claude_paper = claude_commands / "paper.md"
            claude_paper.symlink_to(claude_home / "skills" / "qiongli-workflow" / "workflows" / "paper.md")
            (claude_commands / "custom.md").write_text("user command", encoding="utf-8")

            gemini_workflows = gemini_home / "workflows"
            gemini_workflows.mkdir(parents=True)
            gemini_paper = gemini_workflows / "paper.md"
            gemini_paper.symlink_to(gemini_home / "skills" / "qiongli-workflow" / "workflows" / "paper.md")

            unmanaged = antigravity_home / "skills" / "qiongli-workflow"
            unmanaged.mkdir(parents=True)
            (unmanaged / "README.md").write_text("user data", encoding="utf-8")

            env = _isolated_qiongli_env(temp_root)
            env["CODEX_HOME"] = str(codex_home)
            env["CLAUDE_CODE_HOME"] = str(claude_home)
            env["GEMINI_HOME"] = str(gemini_home)
            env["ANTIGRAVITY_HOME"] = str(antigravity_home)
            env["HERMES_HOME"] = str(hermes_home)
            stdout = io.StringIO()

            with mock.patch.dict(os.environ, env, clear=True), contextlib.redirect_stdout(stdout):
                result = remove(
                    RemoveOptions(
                        project_dir=project_dir,
                        target="all",
                        parts=("globals",),
                    )
                )

            self.assertEqual(result, 0)
            self.assertFalse((codex_home / "skills" / "qiongli-workflow").exists())
            self.assertFalse((claude_home / "skills" / "qiongli-workflow").exists())
            self.assertTrue((gemini_home / "skills" / "qiongli-workflow").exists())
            self.assertFalse(claude_paper.exists())
            self.assertTrue(gemini_paper.exists())
            self.assertTrue((claude_commands / "custom.md").exists())
            self.assertTrue(unmanaged.exists())
            self.assertIn("unmanaged qiongli-workflow path", stdout.getvalue())

    def test_remove_dry_run_keeps_managed_skill(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            codex_home = temp_root / "codex-home"
            skill_dir = codex_home / "skills" / "qiongli-workflow"
            skill_dir.mkdir(parents=True)
            (skill_dir / "SKILL.md").write_text("---\nname: qiongli\n---\n", encoding="utf-8")

            env = _isolated_qiongli_env(temp_root)
            env["CODEX_HOME"] = str(codex_home)
            env["CLAUDE_CODE_HOME"] = str(temp_root / "claude-home")
            env["GEMINI_HOME"] = str(temp_root / "gemini-home")
            env["ANTIGRAVITY_HOME"] = str(temp_root / "antigravity-home")

            stdout = io.StringIO()
            with mock.patch.dict(os.environ, env, clear=True), contextlib.redirect_stdout(stdout):
                result = remove(
                    RemoveOptions(
                        project_dir=temp_root / "project",
                        target="codex",
                        dry_run=True,
                    )
                )

            self.assertEqual(result, 0)
            self.assertTrue(skill_dir.exists())

    def test_remove_globals_removes_stale_discovery_symlink_without_skill_dir(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            claude_home = temp_root / "claude-home"
            command_dir = claude_home / "commands"
            command_dir.mkdir(parents=True)
            stale = command_dir / "paper.md"
            stale.symlink_to(claude_home / "skills" / "qiongli-workflow" / "workflows" / "paper.md")

            env = _isolated_qiongli_env(temp_root)
            env["CLAUDE_CODE_HOME"] = str(claude_home)
            stdout = io.StringIO()
            with mock.patch.dict(os.environ, env, clear=True), contextlib.redirect_stdout(stdout):
                result = remove(
                    RemoveOptions(
                        project_dir=temp_root / "project",
                        target="claude",
                    )
                )

            self.assertEqual(result, 0)
            self.assertFalse(stale.exists())
            self.assertFalse(stale.is_symlink())


class SymlinkAndSummaryTests(unittest.TestCase):
    """Test workflow symlinks and skills-summary bundling."""

    def test_install_creates_workflow_symlinks(self) -> None:
        """After install with target=all, Claude commands/ has workflow symlinks."""
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            project_dir = temp_root / "project"
            project_dir.mkdir(parents=True)
            claude_home = temp_root / "claude-home"
            gemini_home = temp_root / "gemini-home"
            codex_home = temp_root / "codex-home"
            antigravity_home = temp_root / "antigravity-home"
            hermes_home = temp_root / "hermes-home"
            env = _isolated_qiongli_env(temp_root)
            env["CODEX_HOME"] = str(codex_home)
            env["CLAUDE_CODE_HOME"] = str(claude_home)
            env["GEMINI_HOME"] = str(gemini_home)
            env["ANTIGRAVITY_HOME"] = str(antigravity_home)
            env["HERMES_HOME"] = str(hermes_home)
            env["PATH"] = ""

            with mock.patch.dict(os.environ, env, clear=True):
                result = install(
                    InstallOptions(
                        repo_root=REPO_ROOT,
                        project_dir=project_dir,
                        profile="partial",
                        install_cli=False,
                        doctor=False,
                    )
                )

            self.assertEqual(result, 0)

            # Claude: symlinks in commands/
            claude_commands = claude_home / "commands"
            self.assertTrue(claude_commands.is_dir(), "Claude commands/ dir should exist")
            paper_link = claude_commands / "paper.md"
            self.assertTrue(paper_link.is_symlink(), "paper.md should be a symlink")
            self.assertTrue(paper_link.resolve().exists(), "symlink target should exist")
            self.assertIn("qiongli-workflow", str(paper_link.resolve()))

            gemini_workflows = gemini_home / "workflows"
            self.assertFalse(gemini_workflows.exists(), "Gemini workflows/ dir should not be created")

            # All workflows should have Claude command symlinks.
            expected_count = len(list((claude_home / "skills" / "qiongli-workflow" / "workflows").glob("*.md")))
            self.assertEqual(len(list(claude_commands.glob("*.md"))), expected_count)

    def test_skills_summary_bundled_in_package(self) -> None:
        """skills-summary.md should be synced into the skill package."""
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir)
            project_dir = temp_root / "project"
            project_dir.mkdir(parents=True)
            claude_home = temp_root / "claude-home"
            codex_home = temp_root / "codex-home"
            gemini_home = temp_root / "gemini-home"
            antigravity_home = temp_root / "antigravity-home"
            hermes_home = temp_root / "hermes-home"
            env = _isolated_qiongli_env(temp_root)
            env["CODEX_HOME"] = str(codex_home)
            env["CLAUDE_CODE_HOME"] = str(claude_home)
            env["GEMINI_HOME"] = str(gemini_home)
            env["ANTIGRAVITY_HOME"] = str(antigravity_home)
            env["HERMES_HOME"] = str(hermes_home)
            env["PATH"] = ""

            with mock.patch.dict(os.environ, env, clear=True):
                result = install(
                    InstallOptions(
                        repo_root=REPO_ROOT,
                        project_dir=project_dir,
                        profile="partial",
                        install_cli=False,
                        doctor=False,
                    )
                )

            self.assertEqual(result, 0)
            # skills-summary.md present in global skill dir
            summary_path = claude_home / "skills" / "qiongli-workflow" / "skills-summary.md"
            self.assertTrue(summary_path.exists(), "skills-summary.md should be bundled")
            content = summary_path.read_text()
            self.assertIn("Skills Summary", content)
            self.assertIn("question-refiner", content)
            # Should be smaller than skills-core.md
            core_path = claude_home / "skills" / "qiongli-workflow" / "skills-core.md"
            self.assertTrue(core_path.exists())
            self.assertLess(summary_path.stat().st_size, core_path.stat().st_size,
                            "skills-summary.md should be smaller than skills-core.md")


if __name__ == "__main__":
    unittest.main()
