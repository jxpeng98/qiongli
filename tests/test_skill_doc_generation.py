from __future__ import annotations

import unittest
from pathlib import Path

import yaml

from qiongli.source_layout import RepoLayout

from tooling.scripts.generate_skill_docs import generate_skill_reference_docs


REPO_ROOT = Path(__file__).resolve().parents[1]


class SkillDocGenerationTests(unittest.TestCase):
    def test_generated_skill_docs_include_registry_driven_user_facing_fields(self) -> None:
        generated = generate_skill_reference_docs(REPO_ROOT)
        en_doc = generated["docs/reference/skills.md"]

        self.assertIn(
            "The descriptions and use cases below come from the same registry in both languages.",
            en_doc,
        )
        self.assertIn("## 20 research scenarios", en_doc)
        self.assertIn("| Skill | Outcome | When to use |", en_doc)
        self.assertIn("| `question-refiner` | Frame a research question |", en_doc)
        self.assertIn("| `model-collaborator` | Arrange independent review |", en_doc)
        self.assertIn("| `academic-context-maintainer` | Resume or hand off a project |", en_doc)
        registry = yaml.safe_load(
            (RepoLayout(REPO_ROOT).skills / "registry.yaml").read_text(encoding="utf-8")
        )
        continuity = next(
            skill for skill in registry["skills"] if skill["id"] == "academic-context-maintainer"
        )
        self.assertIn(continuity["when_to_use"], en_doc)

    def test_generated_skill_docs_include_localized_registry_metadata(self) -> None:
        generated = generate_skill_reference_docs(REPO_ROOT)
        zh_doc = generated["docs/zh/reference/skills.md"]

        self.assertIn("| `manuscript-architect` | 开题与论文写作 |", zh_doc)
        self.assertIn("准备开题报告、写章节、解释结果、设计图表或整理摘要。", zh_doc)
        self.assertIn("| `proposal-writer` | `manuscript-architect` |", zh_doc)

    def test_generated_skill_docs_include_current_domain_profiles(self) -> None:
        generated = generate_skill_reference_docs(REPO_ROOT)
        en_doc = generated["docs/reference/skills.md"]

        self.assertIn("- `business-management`", en_doc)
        self.assertIn("Auto-generated from `content/skills/registry.yaml`", en_doc)

    def test_generated_skill_docs_include_j_proofread_stage(self) -> None:
        generated = generate_skill_reference_docs(REPO_ROOT)
        en_doc = generated["docs/reference/skills.md"]
        zh_doc = generated["docs/zh/reference/skills.md"]

        self.assertIn("| `final-proofreader` | Edit and verify academic prose |", en_doc)
        self.assertIn("| `final-proofreader` | 学术润色与引文核对 |", zh_doc)
        self.assertNotIn("`J`-level proofread and polishing entrypoints live at the workflow layer today", en_doc)

    def test_generated_docs_match_checkout_and_native_entry(self) -> None:
        for path, content in generate_skill_reference_docs(REPO_ROOT).items():
            with self.subTest(path=path):
                self.assertEqual((REPO_ROOT / path).read_text(encoding="utf-8"), content)
                self.assertIn("$qiongli-paper-read", content)
                self.assertNotIn("task-plan` / `task-run", content)
                self.assertNotIn("(/reference/cli)", content)
                self.assertNotIn("(/zh/reference/cli)", content)

    def test_workflow_skill_overview_lists_current_stages_and_skills(self) -> None:
        workflow = RepoLayout(REPO_ROOT).workflow
        content = (workflow / "SKILL.md").read_text(encoding="utf-8")
        version = (workflow / "VERSION").read_text(encoding="utf-8").strip()
        frontmatter = content.split("---", 2)[1]
        metadata = yaml.safe_load(frontmatter)

        self.assertEqual(metadata["name"], "qiongli")
        self.assertIn(f"Qiongli version: {version}", metadata["description"])
        self.assertIn(f"Qiongli version: {version}", content)
        self.assertIn(f"Installed Qiongli workflow version: `{version}`", content)

        # Discovery must cover the actual registry, rather than a duplicated
        # hand-picked list or a stale stage count in the entrypoint.
        self.assertIn("skills-summary.md", content)
        summary = (REPO_ROOT / "content" / "skills-summary.md").read_text(encoding="utf-8")
        registry = yaml.safe_load((REPO_ROOT / "content" / "skills" / "registry.yaml").read_text())
        discovered = [
            line.split("|")[1].strip()
            for line in summary.splitlines()
            if line.startswith("| ") and not line.startswith("| Skill |")
        ]
        self.assertCountEqual([item["id"] for item in registry["skills"] if item["canonical"]], discovered)
        pages = generate_skill_reference_docs(REPO_ROOT)
        for item in registry["skills"]:
            self.assertTrue((REPO_ROOT / "content" / item["file"]).is_file(), item["id"])
            if item.get("alias_of"):
                self.assertIn(item["alias_of"], discovered)
                for page in pages.values():
                    self.assertEqual(page.count(f"| `{item['id']}` |"), 1)
                    self.assertIn(f"| `{item['id']}` | `{item['alias_of']}` |", page)
