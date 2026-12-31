"""Cross-check the shipped lookup against its contract and capability owners."""
import json
import re
import unittest
from pathlib import Path

import yaml

from scripts.validate_research_standard import parse_task_routes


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
        for task, (_, command) in parse_task_routes(text).items():
            self.assertIn(command[1:], self.flows)
            old = legacy.get(task, "").partition(" ")[0]
            expected = "/" + exceptions[task] if task in exceptions else old
            if task in exceptions:
                self.assertNotEqual(old, expected, task)
            self.assertEqual(command, expected, task)
            required = self.mapping["task_skill_mapping"][task]["required_skills"]
            self.assertEqual(len(set(required)), len(required), task)
            self.assertTrue(required, task)
            self.assertFalse(set(required) - self.cards.keys(), task)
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
        self.assertEqual(required, canonical)
        self.assertEqual(len(canonical), 20)
        for name in canonical:
            self.assertLessEqual(set(registry[name]["depends_on"]), canonical, name)
        for path in (CONTENT / "roles").glob("*.yaml"):
            roles = yaml.safe_load(path.read_text())
            self.assertLessEqual(set(roles.get("preferred_skills", [])), canonical, path)

        methods = {f"references/methods/{f.name}" for f in (REFS / "methods").glob("*.md")}
        linked = set()
        for name in canonical:
            text = (CONTENT / registry[name]["file"]).read_text()
            linked.update(re.findall(r"`(references/methods/[a-z0-9-]+\.md)`", text))
        self.assertEqual(linked, methods)

        # Every historical ID reaches the same detail as the active scenario in one hop.
        for alias in registry.keys() - canonical:
            with self.subTest(alias=alias):
                row = registry[alias]
                owner = row["alias_of"]
                self.assertIn(owner, canonical)
                self.assertLessEqual(set(row["outputs"]), set(registry[owner]["outputs"]))
                body = (CONTENT / row["file"]).read_text()
                self.assertIn(f"`{registry[owner]['file']}`", body)
                target = (CONTENT / registry[owner]["file"]).read_text()
                guides = re.findall(r"`(references/[^`]+?\.md)`", body)
                self.assertTrue(guides)
                for guide in guides:
                    self.assertIn(f"`{guide}`", target)
                    self.assertTrue((WORKFLOW / guide).is_file(), guide)

        subjects = yaml.safe_load((CONTENT / "subjects/catalog.yaml").read_text())["subjects"]
        for subject, profile in subjects.items():
            ids = {ref for group in profile["skill_groups"] for ref in group["skill_refs"]}
            overrides = {item["skill"] for item in profile.get("skill_overrides", [])}
            if subject == "core":
                self.assertEqual(ids, canonical)
            for name in ids & registry.keys():
                self.assertIn(registry[name].get("alias_of", name), ids, subject)
                if name not in canonical:
                    self.assertIn(name, overrides, subject)

        # These legacy operations also share the owner's default artifact paths.
        redirects = {
            "data-management-plan": ("C4", "study-designer"),
            "prereg-writer": ("C5", "study-designer"),
            "credit-taxonomy-helper": ("H1", "submission-packager"),
        }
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

    def test_automatic_entry_descriptions_match_the_workflows(self):
        catalog = json.loads((REFS / "skill-descriptions.json").read_text())
        automatic = json.loads((REFS / "implicit-workflows.json").read_text())
        self.assertEqual(automatic, ["paper", "paper-read"])
        for slug in automatic:
            entry = catalog["qiongli-" + slug]
            source = (WORKFLOW / "workflows" / f"{slug}.md").read_text()
            description = yaml.safe_load(source.split("---", 2)[1])["description"]
            self.assertEqual(entry["en"]["description"], description)
            self.assertTrue(entry["zh"]["description"].strip())

    def test_scenarios_route_by_outcome_and_load_specific_methods(self):
        for task, owner in {
            "C3": "study-designer", "F3": "manuscript-architect",
            "H2_5": "peer-review-simulation", "I3": "code-builder",
            "J2": "final-proofreader", "K3": "presentation-planner",
            "L6": "coursework-architect", "M4": "dissertation-planner",
        }.items():
            self.assertEqual(self.mapping["task_skill_mapping"][task]["required_skills"][0], owner)
        design = (CONTENT / "skills/C_design/study-designer.md").read_text()
        self.assertRegex(design, r"(?m)^- C1 · .*references/methods/variables\.md")
        self.assertRegex(design, r"(?m)^- C3 · .*references/methods/variables\.md")
        variables = (REFS / "methods/variables.md").read_text()
        selection, coding = variables.split("## C3 ·")
        self.assertIn("## C1 ·", selection)
        self.assertIn("validation evidence", selection)
        self.assertIn("missing code never authorizes", coding)
        self.assertIn("## Codebook ·", coding)
        self.assertNotIn("references/methods/", (CONTENT / "skills-summary.md").read_text())

    def test_shared_guides_are_reachable_without_reading_legacy_cards(self):
        active = {name for task in self.mapping["task_skill_mapping"].values()
                  for name in task["required_skills"]}
        registry = yaml.safe_load((CONTENT / "skills/registry.yaml").read_text())["skills"]
        sources = [(WORKFLOW / "SKILL.md").read_text(), *self.flows.values()]
        sources.extend((CONTENT / row["file"]).read_text() for row in registry if row["id"] in active)
        sources.extend(path.read_text() for path in (REFS / "methods").glob("*.md"))
        linked = set(re.findall(r"`references/([\w-]+\.md)`", "\n".join(sources)))
        # The Codex wrapper is a build template, not a research decision.
        guides = {p.name for p in REFS.glob("*.md")} - {"codex-workflow-wrapper.md"}
        self.assertEqual(guides - linked, set())

    def test_shared_forms_preserve_distinct_outputs(self):
        forms = CONTENT / "templates"
        guide = "references/stage-H-submission.md"
        self.assertIn(f"`{guide}`", self.flows["submission-prep"])
        h1 = (WORKFLOW / guide).read_text().split("### H1 —", 1)[1].split("\n### H2 —", 1)[0]
        # Resolve each form from its owning section. The contract independently
        # checks all delivered paths, including missing or duplicated outputs.
        routed = []
        for path in re.findall(r"`(templates/[\w-]+\.md)`", h1):
            outputs = re.findall(r"`(submission/[\w_]+\.md)`", (CONTENT / path).read_text())
            self.assertTrue(outputs, path)
            routed.extend(outputs)
        self.assertCountEqual(routed, self.tasks["H1"]["outputs"])
        declarations = (forms / "submission-checklist.md").read_text()
        roles = declarations.split("Role vocabulary · ")[1].split(".\n")[0]
        self.assertEqual(len({" ".join(role.split()) for role in roles.split(",")}), 14)
        for form, section, output in (
            ("data-management-plan", "Selection", "design/dataset_plan.md"),
            ("data-management-plan", "Management", "data_management_plan.md"),
            ("submission-checklist", "CRediT", "submission/author_contributions_credit.md"),
            ("submission-checklist", "Funding", "submission/funding_statement.md"),
            ("submission-checklist", "Competing interests", "submission/coi_statement.md"),
            ("submission-checklist", "AI use", "submission/ai_disclosure.md"),
            ("instruments", "Interview", "instruments/interview_guide.md"),
            ("instruments", "Survey", "instruments/survey.md"),
            ("ethics-irb-pack", "D1", "ethics_irb.md"),
            ("ethics-irb-pack", "D2", "manuscript/manuscript.md"),
            ("revision", "Matrix", "revision/response_matrix.md"),
            ("revision", "Letter", "revision/response_letter.md"),
            ("synthesis", "E1", "meta_analysis_plan.md"),
            ("synthesis", "E2", "effect_size_table.md"),
            ("synthesis", "E3", "meta_analysis_results.md"),
            ("synthesis", "E5", "synthesis_matrix.md"),
            ("appraisal", "Study", "quality_table.md"),
            ("appraisal", "Result", "rob_[design].md"),
            ("appraisal", "Certainty", "grade_sof.md"),
            ("reporting-checklist", "G1", "reporting_checklist.md"),
            ("reporting-checklist", "G2 · Flow", "screening/prisma_flow.md"),
            ("reporting-checklist", "G2 · PRISMA", "prisma_checklist.md"),
        ):
            text = (forms / f"{form}.md").read_text()
            part = text.partition(f"\n## {section}")[2].partition("\n## ")[0]
            self.assertIn(f"`{output}`", part, form)

    def test_reporting_form_retains_prisma_subitems_and_risk_domains(self):
        forms = CONTENT / "templates"
        reporting = (forms / "reporting-checklist.md").read_text()
        checklist = reporting.partition("## G2 · PRISMA 2020")[2]
        suffixes = {10: "ab", 13: "abcdef", 16: "ab", 20: "abcd", 23: "abcd", 24: "abc"}
        expected = [f"{i}{s}" for i in range(1, 28) for s in suffixes.get(i, [""])]
        self.assertEqual(re.findall(r"^\| (\d+[a-z]?) \|", checklist, re.M), expected)
        appraisal = (forms / "appraisal.md").read_text()
        result = appraisal.partition("## Result")[2].partition("## Certainty")[0]
        questions = [f"{i}.{j}" for i, n in enumerate((3, 7, 4, 5, 3), 1) for j in range(1, n + 1)]
        self.assertEqual(re.findall(r"\b[1-5]\.\d\b", result), questions)

    def test_discipline_sections_preserve_distinct_checks_and_sources(self):
        guide = (REFS / "discipline-guidance.md").read_text()
        for heading, marker in (
            ("Economics, finance and accounting", "parallel trends"),
            ("Business, society and policy", "deductive identification"),
            ("Education and psychology", "clustering"),
            ("Health and biomedical research", "time zero"),
            ("Computing and engineering", "contamination"),
            ("Environment and spatial research", "nondetection"),
            ("Humanities, language and law", "effective date"),
        ):
            section = guide.partition(f"## {heading} · ")[2].partition("\n## ")[0]
            self.assertIn(marker, section, heading)
            self.assertIn("](https://", section, heading)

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

    def test_each_shortcut_is_selectable_once_and_handles_its_task_ids(self):
        root = (WORKFLOW / "SKILL.md").read_text()
        menu = root.split("## Route by intent\n", 1)[1].split("\n## ", 1)[0]
        rows = re.findall(r"^\| [^|]+ \| (.*) \|$", menu, re.M)[1:]
        entries = re.findall(r"`workflows/([\w-]+)\.md`", "\n".join(rows))
        self.assertCountEqual(entries, self.flows.keys() - {"qiongli"})
        routes = self.check_index(ROUTES.read_text())
        for slug in entries:
            with self.subTest(shortcut=slug):
                body = self.flows[slug].split("---\n", 2)[2]
                self.assertEqual(body.count("$ARGUMENTS"), 1)
                self.assertNotRegex(body, r"`workflows/[\w-]+\.md`")
                required = {task for task, command in routes.items() if command == "/" + slug}
                mentioned = set(self.expand(body))
                self.assertFalse(required - mentioned, required - mentioned)
                for stage in {task[0] for task in required}:
                    self.assertIn(f"`references/stage-{stage}-", body)

    def test_native_reading_saves_are_scoped_to_the_linked_method(self):
        workflow = self.flows["paper-read"]
        guide = "references/methods/reading-notes.md"
        self.assertIn(f"`{guide}`", workflow)
        save = (WORKFLOW / guide).read_text().split("## Save packets and notes\n", 1)[1]
        for token in ("--source-packet-file", "--paper-note-file", "sourcePacketContent",
                      "paperNoteContent", "previousSha256", "relativePath", "schemaVersion: 1",
                      "4 MiB", "1–64", "academic-review and filesystem-write approvals",
                      "new capture at the resulting revision"):
            self.assertIn(token, save)
            self.assertNotIn(token, workflow)

    def test_inline_and_range_conflicts(self):
        routes = self.check_index(ROUTES.read_text())
        with self.assertRaisesRegex(AssertionError, "G1"):
            self.check_declarations("paper-write", "IDs: G1", routes)
        with self.assertRaisesRegex(AssertionError, "F2"):
            self.check_declarations("paper-write", "IDs: F1–F3", routes)

    def test_reject_conflict(self):
        with self.assertRaisesRegex(AssertionError, "G1"):
            self.check_index(ROUTES.read_text().replace("/compliance-check G1", "/submission-prep G1"))

    def test_grouped_choices_preserve_independent_contracts(self):
        text = ROUTES.read_text()
        choices = parse_task_routes(text)
        self.assertEqual(len({label for label, _ in choices.values()}), 30)
        for siblings in (("A5", "H5"), ("B4", "D2", "F2"), ("F4", "G3"), ("C3", "C3_5", "C5"),
                         ("H2", "H2_5"), ("I4", "I8", "I9"), ("K1", "K2", "K3", "K4")):
            self.assertEqual(len({choices[task][0] for task in siblings}), 1, siblings)
        for left, right in (("B1", "B2"), ("H2", "H3"), ("H1", "H5")):
            self.assertNotEqual(choices[left][0], choices[right][0])
        deps = self.contract["dependency_catalog"]
        self.assertEqual(deps["G3"]["prerequisites_all"], ["F4"])
        self.assertEqual(deps["C3_5"]["prerequisites_all"], ["C3"])
        self.assertEqual(deps["B4"]["prerequisites_any"], ["B1", "B2"])
        self.assertEqual(self.tasks["G3"]["outputs"], self.tasks["F4"]["outputs"][:1])
        self.assertNotEqual(self.mapping["task_execution"]["G3"]["quality_gates"],
                            self.mapping["task_execution"]["F4"]["quality_gates"])
        self.assertNotEqual(self.tasks["K3"]["outputs"], self.tasks["K4"]["outputs"])

    def test_reject_missing_duplicate_or_malformed_variant(self):
        text = ROUTES.read_text()
        for replacement in ("", ", C3 other", ", C3_5", ", C3x invalid"):
            with self.subTest(replacement=replacement), self.assertRaises((AssertionError, ValueError)):
                self.check_index(text.replace(", C3_5 robustness", replacement))

    def test_outputs(self):
        self.check_outputs((REFS / "workflow-contract.md").read_text())

    def test_formal_routes_use_shipped_contracts(self):
        text = ROUTES.read_text()
        for name, sections in (
            ("research-workflow-contract", ("dependency_catalog",)),
            ("mcp-agent-capability-map", ("task_skill_mapping", "task_execution")),
        ):
            self.assertIn(f"`standards/{name}.yaml`", text)
            contract = load(name)
            for section in sections:
                self.assertIn(f"`{section}`", text)
                self.assertEqual(contract[section].keys(), self.tasks.keys())
        self.assertIn("`references/workflow-contract.md`", text)
        for task in self.tasks.values():
            for output in task["outputs"]:
                self.assertNotIn(output, text)
        for item in self.mapping["task_skill_mapping"].values():
            self.assertNotIn(", ".join(item["required_skills"]), text)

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
        for task in ("K3", "K4"):
            for path in self.tasks[task]["outputs"]:
                self.assertIn(path, self.flows["academic-present"])
