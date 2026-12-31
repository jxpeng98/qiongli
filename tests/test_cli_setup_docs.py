from __future__ import annotations

import re
import subprocess
import unittest
from tooling.scripts.release_version import parse_release_version
from pathlib import Path


from tests._isolation import isolate as setUpModule


REPO_ROOT = Path(__file__).resolve().parents[1]


DOC_PATHS = (
    Path("docs/legacy/install.md"),
    Path("docs/zh/legacy/install.md"),
    Path("docs/reference/cli.md"),
    Path("docs/zh/reference/cli.md"),
)


class CLISetupDocsTests(unittest.TestCase):
    def test_site_search_and_chinese_navigation_keep_current_scope(self) -> None:
        script = """
import assert from 'node:assert/strict';
const {default: config} = await import(process.argv[2]);
const render = config.locales.root.themeConfig.search.options._render;
let calls = 0;
const md = {render: () => { calls++; return '<p>current guide</p>'; }};
for (const path of ['superpowers/plans/old.md', 'zh/architecture/decisions/old.md', 'audits/old.md', 'legacy/install.md', 'zh/legacy/upgrade.md', 'development/ctr-201-cli-runtime-freeze.md', 'maintainer/skill-quality-gap-report.md']) {
  assert.equal(render('old', {relativePath:path}, md), '');
}
assert.equal(calls, 0);
assert.equal(render('current', {relativePath:'guide/cli-2x.md'}, md), '<p>current guide</p>');
assert.equal(render('legacy', {relativePath:'guide/install.md', frontmatter:{search:false}}, md), '');
const zh = config.locales.zh.themeConfig;
for (const item of [...zh.nav, ...Object.values(zh.sidebar).flatMap(groups => groups.flatMap(group => group.items))]) {
  assert.ok(item.link.startsWith('/zh/'), item.link);
}
"""
        checked = subprocess.run(["node", "--input-type=module", "-", (REPO_ROOT / "docs/.vitepress/config.mjs").as_uri()], input=script,
                                 cwd=Path.home(), text=True, capture_output=True)
        self.assertEqual(checked.returncode, 0, checked.stderr)

    def test_current_entry_pages_use_the_native_contract(self) -> None:
        for path in ("README.md", "README_CN.md", "docs/index.md", "docs/zh/index.md",
                     "docs/quickstart.md", "docs/zh/quickstart.md"):
            text = (REPO_ROOT / path).read_text(encoding="utf-8")
            with self.subTest(path=path):
                self.assertIn("cli-2x", text)
                self.assertIn("qiongli", text)
                self.assertNotIn("Python 3.12+", text)
                self.assertNotIn("qiongli install --target all", text)
                self.assertNotIn("qiongli@1.17.0", text)
        for path in ("docs/guide/cli-2x.md", "docs/zh/guide/cli-2x.md"):
            text = (REPO_ROOT / path).read_text(encoding="utf-8")
            version = re.search(r"cargo install qiongli --version (\S+)", text).group(1)
            self.assertIn(f"qiongli=={parse_release_version(version).package_version}", text)
            for token in ("{#installation-state}", "{#research-graph}", "qiongli content --json"):
                self.assertIn(token, text)

    def test_cli_setup_docs_cover_wizard_flags_and_choices(self) -> None:
        for path in DOC_PATHS:
            content = (REPO_ROOT / path).read_text(encoding="utf-8")
            with self.subTest(path=str(path)):
                for token in (
                    "qiongli setup",
                    "--dry-run",
                    "--no-doctor",
                    "subject",
                    "coverage",
                    "--mode",
                    "--overwrite",
                ):
                    self.assertIn(token, content)
                self.assertRegex(content, re.compile(r"install.*upgrade|安装.*升级", re.S))
                self.assertRegex(content, re.compile(r"CLI (directory|目录)|shell CLI"))
                self.assertRegex(content, re.compile(r"provider (config|配置)|provider config"))

    def test_cli_setup_docs_keep_scriptable_npm_install_examples(self) -> None:
        guide_core_install = 'qiongli install --subject core --target all --project-dir "$PWD"'

        for path in (Path("docs/legacy/install.md"), Path("docs/zh/legacy/install.md")):
            content = (REPO_ROOT / path).read_text(encoding="utf-8")
            with self.subTest(path=str(path)):
                self.assertIn("qiongli setup", content)
                self.assertIn(guide_core_install, content)

    def test_cli_setup_docs_disclose_npm_full_runtime_boundary(self) -> None:
        for path in (
            Path("docs/legacy/install.md"),
            Path("docs/zh/legacy/install.md"),
            Path("docs/reference/cli.md"),
            Path("docs/zh/reference/cli.md"),
            Path("packages/npm-qiongli/README.md"),
        ):
            content = (REPO_ROOT / path).read_text(encoding="utf-8")
            setup_snippet = self._extract_setup_snippet(content)
            with self.subTest(path=str(path)):
                self.assertRegex(
                    setup_snippet,
                    re.compile(r"Python-free asset manager|免 Python 资产管理器|无 Python 资产管理器"),
                )
                self.assertIn("pipx install qiongli", setup_snippet)
                self.assertRegex(
                    setup_snippet,
                    re.compile(r"full runtime commands|完整运行时命令|full runtime"),
                )
                self.assertIn("qiongli install", setup_snippet)
                self.assertNotIn("Python 3.12+", setup_snippet)
                self.assertNotIn("PyYAML", setup_snippet)
                self.assertNotRegex(setup_snippet, re.compile(r"Python bridge|Python 桥"))

    def test_cli_setup_reference_documents_provider_boundaries(self) -> None:
        expectations = {
            Path("docs/reference/cli.md"): (
                (r"doctor/capability checks", r"\b[Ss]ecrets\b", r"generated research artifacts"),
                r"provider config",
            ),
            Path("docs/zh/reference/cli.md"): (
                (r"doctor|验证|检查", r"capability|能力", r"secrets|密钥|凭据", r"generated research artifacts|生成的研究"),
                r"provider (config|配置)|provider config",
            ),
        }
        for path, (boundary_patterns, provider_pattern) in expectations.items():
            content = (REPO_ROOT / path).read_text(encoding="utf-8")
            setup_section = self._extract_setup_section(content)
            with self.subTest(path=str(path)):
                for token in ("qiongli provider setup", "qiongli provider doctor"):
                    self.assertIn(token, setup_section)
                for pattern in boundary_patterns:
                    self.assertRegex(setup_section, re.compile(pattern))
                self.assertRegex(setup_section, re.compile(provider_pattern))

    def test_cli_setup_sections_do_not_frame_desktop_or_mcpb_installation(self) -> None:
        for path in DOC_PATHS:
            content = (REPO_ROOT / path).read_text(encoding="utf-8")
            setup_snippet = self._extract_setup_snippet(content)
            with self.subTest(path=str(path)):
                self.assertNotRegex(setup_snippet, re.compile(r"\bDesktop\b|MCPB|provider companion"))

    def test_codex_plugin_install_documents_plugin_bundled_mcp(self) -> None:
        install = (REPO_ROOT / "docs" / "legacy" / "install.md").read_text(encoding="utf-8")
        cli = (REPO_ROOT / "docs" / "reference" / "cli.md").read_text(encoding="utf-8")
        troubleshooting = (REPO_ROOT / "docs" / "guide" / "troubleshooting.md").read_text(
            encoding="utf-8"
        )

        self.assertIn("plugin-bundled MCP", install)
        self.assertIn("does not write `~/.codex/config.toml`", install)
        self.assertIn("standalone MCP fallback", cli)
        self.assertIn("plugin_mcp", cli)
        self.assertIn("standalone_mcp", cli)
        self.assertIn("qiongli_literature_status", troubleshooting)

    def test_zh_codex_plugin_install_documents_plugin_bundled_mcp(self) -> None:
        install = (REPO_ROOT / "docs" / "zh" / "legacy" / "install.md").read_text(encoding="utf-8")
        cli = (REPO_ROOT / "docs" / "zh" / "reference" / "cli.md").read_text(encoding="utf-8")
        troubleshooting = (
            REPO_ROOT / "docs" / "zh" / "guide" / "troubleshooting.md"
        ).read_text(encoding="utf-8")

        self.assertIn("插件内置 MCP", install)
        self.assertIn("不会写入 `~/.codex/config.toml`", install)
        self.assertIn("standalone MCP fallback", cli)
        self.assertIn("plugin_mcp", cli)
        self.assertIn("standalone_mcp", cli)
        self.assertIn("qiongli_literature_status", troubleshooting)

    def test_install_docs_do_not_mark_literature_search_full_runtime_only(self) -> None:
        content = (REPO_ROOT / "docs" / "legacy" / "install.md").read_text(encoding="utf-8")

        self.assertIn("bundled runtime covers literature-provider tools", content)
        self.assertNotIn(
            "Full runtime commands, including `qiongli_literature_search`",
            content,
        )
        self.assertIn("Python-backed orchestration tools", content)

    def test_zh_install_docs_do_not_mark_literature_search_full_runtime_only(self) -> None:
        content = (REPO_ROOT / "docs" / "zh" / "legacy" / "install.md").read_text(encoding="utf-8")

        self.assertIn("内置 literature-provider tools", content)
        self.assertNotIn(
            "需要 `qiongli_literature_search`、`qiongli_task_plan`",
            content,
        )
        self.assertIn("Python-backed orchestration tools", content)

    def test_troubleshooting_docs_route_native_search_before_strategy_only(self) -> None:
        docs = {
            "docs/guide/troubleshooting.md": (
                REPO_ROOT / "docs" / "guide" / "troubleshooting.md"
            ).read_text(encoding="utf-8"),
            "docs/zh/guide/troubleshooting.md": (
                REPO_ROOT / "docs" / "zh" / "guide" / "troubleshooting.md"
            ).read_text(encoding="utf-8"),
        }

        for label, content in docs.items():
            with self.subTest(label=label):
                for token in (
                    "strategy_only",
                    "native_only",
                    "hybrid_search",
                    "qiongli_search_plan",
                    "MCP servers",
                    "native search",
                ):
                    self.assertIn(token, content)

    def _extract_setup_section(self, content: str) -> str:
        match = re.search(
            r"### 2\.2 `qiongli setup`.*?(?=\n### 2\.3 `qiongli install`)",
            content,
            flags=re.S,
        )
        self.assertIsNotNone(match)
        return match.group(0)

    def _extract_setup_snippet(self, content: str) -> str:
        for heading in ("Recommended CLI Setup Wizard", "推荐的 CLI Setup Wizard"):
            marker = content.find(heading)
            if marker != -1:
                end = content.find("\n##", marker + len(heading))
                return content[marker:] if end == -1 else content[marker:end]

        marker = content.find("qiongli setup")
        self.assertNotEqual(marker, -1)
        start = max(0, marker - 500)
        end = min(len(content), marker + 1500)
        return content[start:end]


if __name__ == "__main__":
    unittest.main()
