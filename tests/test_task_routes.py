"""Cross-check the shipped lookup against its contract and capability owners."""
import re
import unittest
from pathlib import Path

import yaml


CONTENT = Path(__file__).resolve().parents[1] / "content"
WORKFLOW = CONTENT / "workflow"
REFS = WORKFLOW / "references"
ROUTES = REFS / "task-routes.md"


def load(name):
    return yaml.safe_load((CONTENT / "standards" / f"{name}.yaml").read_text())


class TaskRoutes(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.contract = load("research-workflow-contract")
        cls.tasks = cls.contract["task_catalog"]
        cls.mapping = load("mcp-agent-capability-map")
        cls.cards = cls.mapping["skill_catalog"]
        cls.flows = {p.stem: p.read_text() for p in (WORKFLOW / "workflows").glob("*.md")}

    def check_index(self, text):
        # Frozen mapping uses prose for these actions and predates dedicated G checks.
        exceptions = {
            "B5": "lit-review", "B6": "lit-review",  # bibliography and mapping
            "C4": "study-design", "F4": "paper-write",  # data plan and claims
            "G1": "compliance-check", "G2": "compliance-check",  # old H/B routes
            "G3": "compliance-check", "G4": "compliance-check",  # integrity and tone
            "H5": "paper",  # manuscript-first journal fit
            "I9": "code-build",  # missing packaging task
            **{f"K{i}": "academic-present" for i in range(1, 5)},  # absent stage
        }
        legacy = self.contract["platform_mapping"]["claude_code"]
        routes = {}
        for line in text.splitlines():
            if not line.startswith("| ") or line.startswith("| ID "):
                continue
            task, command, skills, outputs = line.strip("| ").split(" | ")
            self.assertNotIn(task, routes)
            self.assertIn(command[1:], self.flows)
            old = legacy.get(task, "").partition(" ")[0]
            expected = "/" + exceptions[task] if task in exceptions else old
            if task in exceptions:
                self.assertNotEqual(old, expected, task)
            self.assertEqual(command, expected, task)
            required = self.mapping["task_skill_mapping"][task]["required_skills"]
            self.assertEqual(skills.split(", "), required, task)
            self.assertFalse(set(required) - self.cards.keys(), task)
            self.assertEqual(outputs.split(", "), self.tasks[task]["outputs"], task)
            routes[task] = command
        self.assertEqual(routes.keys(), self.tasks.keys())
        return routes

    def test_internal_card_ownership(self):
        rows = yaml.safe_load((CONTENT / "skills/registry.yaml").read_text())["skills"]
        registry = {row["id"]: row for row in rows}
        self.assertCountEqual([row["id"] for row in rows], self.cards)
        required = {name for task in self.mapping["task_skill_mapping"].values()
                    for name in task["required_skills"]}
        canonical = {row["id"] for row in rows if row["canonical"] and not row.get("deprecated")}
        self.assertLessEqual(required, canonical)
        self.assertEqual(canonical - required, {
            "data-dictionary-builder", "variable-operationalizer", "proposal-writer", "boundary-interviewer",
        })
        redirects = {
            "data-management-plan": ("C4", "study-designer"),
            "prereg-writer": ("C5", "study-designer"),
            "credit-taxonomy-helper": ("H1", "submission-packager"),
        }
        self.assertEqual(registry.keys() - canonical, redirects.keys())
        for name in canonical:
            self.assertFalse(set(registry[name]["depends_on"]) & redirects.keys(), name)
        for alias, (task, owner) in redirects.items():
            with self.subTest(alias=alias):
                self.assertEqual(registry[alias]["alias_of"], owner)
                self.assertIn(owner, self.mapping["task_skill_mapping"][task]["required_skills"])
                text = (CONTENT / registry[alias]["file"]).read_text()
                _, metadata, body = text.split("---", 2)
                self.assertIn(f"`{registry[owner]['file']}`", body)
                self.assertIn(f"`{task}`", body)
                target = (CONTENT / registry[owner]["file"]).read_text()
                outputs = yaml.safe_load(metadata)["outputs"]
                self.assertEqual([item["type"] for item in outputs], registry[alias]["outputs"])
                self.assertEqual([item["artifact"] for item in outputs], self.cards[alias]["default_outputs"])
                for item in outputs:
                    self.assertIn(item, yaml.safe_load(target.split("---", 2)[1])["outputs"])
                    self.assertIn(item["artifact"], self.cards[owner]["default_outputs"])
                    self.assertIn(item["artifact"], self.tasks[task]["outputs"])

    def test_lookup(self):
        self.assertEqual((len(self.tasks), len(self.flows), len(self.cards)), (76, 21, 82))
        self.assertLessEqual(ROUTES.stat().st_size, 12800)
        source = (CONTENT / "standards/mcp-agent-capability-map.yaml").read_text()
        catalog = source.split("\nskill_catalog:\n")[1].split("\nskill_boundary_notes:")[0]
        self.assertCountEqual(re.findall(r"^  ([\w-]+):", catalog, re.M), self.cards.keys())
        routes = self.check_index(ROUTES.read_text())
        for page in (WORKFLOW / "SKILL.md", REFS / "platform-routing.md"):
            self.assertIn("references/task-routes.md", page.read_text())
        menu = self.flows["paper"]
        self.assertIn("references/task-routes.md", menu)
        self.assertIn("references/workflow-contract.md", menu)
        # The shared entry is the intent index, even for explicit-only wrappers.
        root = (WORKFLOW / "SKILL.md").read_text()
        self.assertEqual(set(re.findall(r"`workflows/([\w-]+)\.md`", root)), self.flows.keys() - {"qiongli"})
        for card in re.findall(r"`(skills/[\w_]+/[\w-]+\.md)`", root):
            self.assertTrue((CONTENT / card).is_file(), card)
        self.assertIn("SKILL.md", self.flows["qiongli"])
        for line in (REFS / "platform-routing.md").read_text().splitlines():
            command = re.search(r"`(/[\w-]+)", line)
            if command:
                for task in re.findall(r"`([A-M]\d(?:_5)?)`", line):
                    self.assertEqual(command[1], routes[task], line)
        for slug, text in self.flows.items():
            self.check_declarations(slug, text, routes)
        for kind, target, scope in re.findall(
            r"`(workflows|skills/[\w_]+)/([\w-]+)\.md` \(([^)]*)\)", (WORKFLOW / "SKILL.md").read_text()
        ):
            for task in self.expand(scope):
                if kind == "workflows":
                    self.assertEqual("/" + target, routes[task], task)
                else:
                    self.assertIn(target, self.mapping["task_skill_mapping"][task]["required_skills"], task)

    def expand(self, text):
        for first, last in re.findall(r"\b([A-M]\d(?:_5)?)(?:\s*[–-]\s*([A-M]\d(?:_5)?))?\b", text):
            self.assertIn(first, self.tasks)
            if not last:
                yield first
                continue
            self.assertIn(last, self.tasks)
            self.assertEqual(first[0], last[0])
            self.assertLessEqual(first, last)
            yield from (task for task in self.tasks if first <= task <= last)
        if re.fullmatch("[A-M]", text):
            yield from (task for task in self.tasks if task.startswith(text))

    def check_declarations(self, slug, text, routes):
        pattern = r"(?:Canonical Task IDs?:|^IDs:|^## Task IDs)(.*?)(?:\n\n(?!\|)|\Z)"
        for block in re.findall(pattern, text, re.S | re.M):
            for task in self.expand(block):
                self.assertEqual("/" + slug, routes[task], task)

    def test_inline_and_range_conflicts(self):
        routes = self.check_index(ROUTES.read_text())
        with self.assertRaisesRegex(AssertionError, "G1"):
            self.check_declarations("paper-write", "IDs: G1", routes)
        with self.assertRaisesRegex(AssertionError, "F2"):
            self.check_declarations("paper-write", "IDs: F1–F3", routes)

    def test_reject_conflict(self):
        with self.assertRaisesRegex(AssertionError, "G1"):
            self.check_index(ROUTES.read_text().replace("G1 | /compliance-check", "G1 | /submission-prep"))

    def test_outputs(self):
        self.check_outputs((REFS / "workflow-contract.md").read_text())

    def test_valid_output_on_wrong_task(self):
        table = (REFS / "workflow-contract.md").read_text()
        with self.assertRaisesRegex(AssertionError, "A1"):
            self.check_outputs(table.replace("framing/research_question.md", "reporting_checklist.md", 1))

    def check_outputs(self, table):
        rows = re.findall(r"^\| `(\w+)` \| [A-M] \|[^|]+\| (.*) \|$", table, re.M)
        self.assertCountEqual([task for task, _ in rows], self.tasks.keys())
        for page in REFS.glob("stage-*.md"):
            text = page.read_text()
            rows.extend(re.findall(r"^- `(\w+)` → (.*)$", text, re.M))
            for task, block in re.findall(r"## (K\d) .*?Outputs:\n\n(.*?)\n\n", text, re.S):
                rows.append((task, block.replace("RESEARCH/[topic]/", "")))
        for task, paths in rows:
            self.assertCountEqual(re.findall(r"`([^`]+)`", paths), self.tasks[task]["outputs"], task)
        for name, entry in self.cards.items():
            text = (CONTENT / entry["file"]).read_text()
            card = yaml.safe_load(text.split("---", 2)[1])
            self.assertEqual(name, card["id"])
            self.assertCountEqual([x["artifact"] for x in card["outputs"]], entry["default_outputs"], name)
        for task in ("K3", "K4", "H1"):
            slug = "submission-prep" if task == "H1" else "academic-present"
            for path in self.tasks[task]["outputs"]:
                self.assertIn(path, self.flows[slug])
