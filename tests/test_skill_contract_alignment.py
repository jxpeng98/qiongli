from __future__ import annotations

import re
import unittest
from pathlib import Path

from qiongli.source_layout import RepoLayout

import yaml


REPO_ROOT = Path(__file__).resolve().parents[1]
QUALITATIVE_CODING = RepoLayout(REPO_ROOT).skills / "E_synthesis" / "qualitative-coding.md"
DISCUSSION_WRITER = RepoLayout(REPO_ROOT).skills / "F_writing" / "discussion-writer.md"
LIMITATION_AUDITOR = RepoLayout(REPO_ROOT).skills / "H_submission" / "limitation-auditor.md"
PROPOSAL_WRITER = RepoLayout(REPO_ROOT).skills / "F_writing" / "proposal-writer.md"
ARTIFACT_TYPES = RepoLayout(REPO_ROOT).schemas / "artifact-types.yaml"
ACADEMIC_WRITE_WORKFLOW = RepoLayout(REPO_ROOT).workflow / "workflows" / "academic-write.md"
CAPABILITY_MAP = RepoLayout(REPO_ROOT).standards / "mcp-agent-capability-map.yaml"
WORKFLOW_CONTRACT = RepoLayout(REPO_ROOT).standards / "research-workflow-contract.yaml"
WORKFLOW_REFERENCE = RepoLayout(REPO_ROOT).workflow / "references" / "workflow-contract.md"
STAGE_E_REFERENCE = RepoLayout(REPO_ROOT).workflow / "references" / "stage-E-synthesis.md"
STAGE_F_REFERENCE = RepoLayout(REPO_ROOT).workflow / "references" / "stage-F-writing.md"
REGISTRY = RepoLayout(REPO_ROOT).skills / "registry.yaml"


class SkillContractAlignmentTests(unittest.TestCase):
    def test_rebuttal_outputs_match_registry_types_and_template_destinations(self) -> None:
        entries = yaml.safe_load(REGISTRY.read_text(encoding="utf-8"))["skills"]
        entry = next(item for item in entries if item["id"] == "rebuttal-assistant")
        card = (REPO_ROOT / "content" / entry["file"]).read_text(encoding="utf-8")
        outputs = yaml.safe_load(card.split("---", 2)[1])["outputs"]
        sections = {"ResponseToReviewers": "Matrix", "ResponseLetter": "Letter"}
        self.assertCountEqual([item["type"] for item in outputs], entry["outputs"])
        self.assertCountEqual(entry["outputs"], sections)
        template = (REPO_ROOT / "content/templates/revision.md").read_text(encoding="utf-8")
        contract = yaml.safe_load(WORKFLOW_CONTRACT.read_text(encoding="utf-8"))
        required = contract["task_catalog"]["H2"]["outputs"]
        for item in outputs:
            with self.subTest(artifact=item["type"]):
                section = template.split(f"## {sections[item['type']]}\n", 1)[1].split("\n## ", 1)[0]
                self.assertIn(f"`{item['artifact']}`", section)
                self.assertIn(Path(item["artifact"]).parent.as_posix() + "/", required)

    def test_interpretation_cards_match_f3_output_paths_and_registry_types(self) -> None:
        contract = yaml.safe_load(WORKFLOW_CONTRACT.read_text(encoding="utf-8"))
        registry = yaml.safe_load(REGISTRY.read_text(encoding="utf-8"))
        entries = {item["id"]: item for item in registry["skills"]}
        for name in ("analysis-interpreter", "effect-size-interpreter"):
            entry = entries[name]
            card = (REPO_ROOT / "content" / entry["file"]).read_text(encoding="utf-8")
            metadata = yaml.safe_load(card.split("---", 2)[1])
            with self.subTest(skill=name):
                self.assertTrue(metadata["outputs"])
                for output in metadata["outputs"]:
                    self.assertIn(output["artifact"], contract["task_catalog"]["F3"]["outputs"])
                    self.assertIn(output["type"], entry["outputs"])

    def test_skill_files_use_canonical_artifact_paths(self) -> None:
        qualitative = QUALITATIVE_CODING.read_text(encoding="utf-8")
        discussion = DISCUSSION_WRITER.read_text(encoding="utf-8")
        limitation = LIMITATION_AUDITOR.read_text(encoding="utf-8")

        self.assertIn('artifact: "synthesis/qualitative_data_dictionary.md"', qualitative)
        self.assertIn('artifact: "synthesis/thematic_codebook.md"', qualitative)
        self.assertNotIn('artifact: "data_dictionary.md"', qualitative)
        self.assertNotIn('artifact: "thematic_codebook.md"', qualitative)

        self.assertIn('artifact: "manuscript/discussion.md"', discussion)
        self.assertIn('artifact: "manuscript/discussion_story_spine.md"', discussion)
        self.assertNotIn('artifact: "manuscript_fragments/06_discussion.md"', discussion)
        self.assertNotIn('artifact: "tools/discussion_story_spine.md"', discussion)

        self.assertIn('artifact: "revision/limitations_audit.md"', limitation)
        self.assertIn('artifact: "revision/limitation_mitigations.md"', limitation)
        self.assertNotIn('artifact: "tools/limitations_audit.md"', limitation)
        self.assertNotIn('artifact: "tools/limitation_mitigations.md"', limitation)

    def test_proposal_writer_contract_is_registered(self) -> None:
        registry = yaml.safe_load(REGISTRY.read_text(encoding="utf-8"))
        entries = {item["id"]: item for item in registry["skills"]}

        self.assertIn("proposal-writer", entries)
        proposal_entry = entries["proposal-writer"]
        self.assertEqual(proposal_entry["stage"], "F_writing")
        self.assertEqual(proposal_entry["file"], "skills/F_writing/proposal-writer.md")
        self.assertIn("ResearchProposal", proposal_entry["outputs"])

        artifact_payload = yaml.safe_load(ARTIFACT_TYPES.read_text(encoding="utf-8"))
        artifact_names = {item["name"]: item for item in artifact_payload["artifact_types"]}
        self.assertIn("ResearchProposal", artifact_names)
        self.assertIn("proposal-writer", artifact_names["ResearchProposal"]["produced_by"])

        proposal = PROPOSAL_WRITER.read_text(encoding="utf-8")
        self.assertIn('artifact: "proposal/research_proposal.md"', proposal)
        self.assertIn("not a preregistration", proposal)
        self.assertIn("opening report", proposal.lower())
        self.assertIn("开题报告", proposal)

        academic_write = ACADEMIC_WRITE_WORKFLOW.read_text(encoding="utf-8")
        self.assertIn("`references/stage-F-writing.md`", academic_write)
        self.assertIn("`references/stage-F-writing.md`", proposal)
        self.assertIn("research proposal", academic_write)
        self.assertIn("Proposal / opening report", academic_write)
        self.assertIn("开题报告", academic_write)

        stage_f = STAGE_F_REFERENCE.read_text(encoding="utf-8")
        self.assertIn("proposal/research_proposal.md", stage_f)
        self.assertIn("opening report", stage_f.lower())

    def test_capability_map_matches_canonical_outputs(self) -> None:
        content = CAPABILITY_MAP.read_text(encoding="utf-8")

        self.assertIn('      - "synthesis/qualitative_data_dictionary.md"', content)
        self.assertIn('      - "synthesis/thematic_codebook.md"', content)
        self.assertIn('      - "manuscript/discussion.md"', content)
        self.assertIn('      - "manuscript/discussion_story_spine.md"', content)
        self.assertIn('      - "revision/limitations_audit.md"', content)
        self.assertIn('      - "revision/limitation_mitigations.md"', content)
        self.assertNotIn('      - "manuscript_fragments/06_discussion.md"', content)
        self.assertNotIn('      - "tools/discussion_story_spine.md"', content)
        self.assertNotIn('      - "tools/limitations_audit.md"', content)
        self.assertNotIn('      - "tools/limitation_mitigations.md"', content)

    def test_qualitative_coding_is_attached_to_integrated_synthesis(self) -> None:
        tasks = yaml.safe_load(CAPABILITY_MAP.read_text())["task_skill_mapping"]
        for task in ("E4", "E5"):
            self.assertIn("evidence-synthesizer", tasks[task]["required_skills"])
        card = (QUALITATIVE_CODING.parent / "evidence-synthesizer.md").read_text()
        self.assertIn("references/stage-E-synthesis.md", QUALITATIVE_CODING.read_text())
        self.assertRegex(card, r"(?m)^- E4 .*references/stage-E-synthesis\.md")
        self.assertRegex(card, r"(?m)^- E5 · .*codebook.*references/stage-E-synthesis\.md")
        appraisal, integration = STAGE_E_REFERENCE.read_text().split("## E5 —")
        self.assertNotIn("### Qualitative coding", appraisal)
        self.assertIn("### Qualitative coding", integration)
        self.assertIn("synthesis/thematic_codebook.md", integration)

    def test_workflow_contract_includes_new_canonical_outputs(self) -> None:
        contract = WORKFLOW_CONTRACT.read_text(encoding="utf-8")
        reference = WORKFLOW_REFERENCE.read_text(encoding="utf-8")
        stage_e = STAGE_E_REFERENCE.read_text(encoding="utf-8")

        for expected in (
            "synthesis/qualitative_data_dictionary.md",
            "synthesis/thematic_codebook.md",
            "manuscript/discussion.md",
            "manuscript/discussion_story_spine.md",
            "revision/limitations_audit.md",
            "revision/limitation_mitigations.md",
        ):
            self.assertIn(expected, contract)
            self.assertIn(expected, reference)

        self.assertIn("synthesis/qualitative_data_dictionary.md", stage_e)
        self.assertIn("synthesis/thematic_codebook.md", stage_e)


if __name__ == "__main__":
    unittest.main()
