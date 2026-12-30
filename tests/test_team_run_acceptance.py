from __future__ import annotations

import unittest
from datetime import datetime, timezone
from pathlib import Path

from qiongli.team_run_acceptance import (
    render_team_run_receipt,
    summarize_team_run_result,
)
from qiongli.source_layout import RepoLayout

REPO_ROOT = Path(__file__).resolve().parents[1]
LAYOUT = RepoLayout(REPO_ROOT)


class TeamRunAcceptanceTests(unittest.TestCase):
    def test_summarize_team_run_result_extracts_metrics_and_observations(self) -> None:
        raw_result = {
            "task_description": "H3 empirical acceptance-probe",
            "confidence": 0.0,
            "merged_analysis": (
                "## Team-Run: H3 (run_id=test)\n\n"
                "- Partition strategy: by_reviewer_persona\n"
                "- Work units dispatched: 3\n"
                "- Successful shards: 0/3\n"
                "- Barrier status: blocked\n"
                "- Consensus policy: union_with_priority\n"
                "- Profile: default\n\n"
                "## Routing Notes\n"
                "- Worker domain_expert failed (claude): claude CLI not found in PATH. Please install it first.\n"
                "- Worker reviewer_2 failed (codex): codex CLI not found in PATH. Please install it first.\n"
                "- Barrier policy=block: halting because not all workers succeeded.\n"
            ),
        }

        summary = summarize_team_run_result(raw_result, ["python3", "-m", "bridges.orchestrator"], 0)

        self.assertEqual(summary.task_id, "H3")
        self.assertEqual(summary.paper_type, "empirical")
        self.assertEqual(summary.topic, "acceptance-probe")
        self.assertEqual(summary.barrier_status, "blocked")
        self.assertEqual(summary.work_units, "3")
        self.assertEqual(summary.successful_shards, "0/3")
        self.assertEqual(len(summary.blocking_observations), 2)

    def test_render_team_run_receipt_includes_summary_and_json(self) -> None:
        raw_result = {
            "task_description": "B1 systematic-review acceptance-probe",
            "confidence": 0.0,
            "merged_analysis": (
                "## Team-Run: B1 (run_id=test)\n\n"
                "- Work units dispatched: 1\n"
                "- Successful shards: 0/1\n"
                "- Barrier status: blocked\n"
                "- Profile: default\n\n"
                "## Routing Notes\n"
                "- Worker batch_1 failed (codex): network error\n"
            ),
        }
        summary = summarize_team_run_result(raw_result, ["python3", "cmd"], 0)
        receipt = render_team_run_receipt(
            summary,
            generated_at=datetime(2026, 4, 2, 10, 53, tzinfo=timezone.utc),
            git_commit="abc123",
        )

        self.assertIn("# Team-Run Acceptance Receipt — B1", receipt)
        self.assertIn("Barrier Status: blocked", receipt)
        self.assertIn("Worker batch_1 failed (codex): network error", receipt)
        self.assertIn('"task_description": "B1 systematic-review acceptance-probe"', receipt)

    def test_collaboration_docs_and_receipts_are_present(self) -> None:
        doc_en = (REPO_ROOT / "docs" / "advanced" / "agent-skill-collaboration.md").read_text(encoding="utf-8")
        doc_zh = (REPO_ROOT / "docs" / "zh" / "advanced" / "agent-skill-collaboration.md").read_text(encoding="utf-8")

        for guide in (doc_en, doc_zh):
            self.assertIn("templates/agent-handoff.md", guide)
            self.assertIn("templates/agent-review-packet.md", guide)
        self.assertIn("Actual reviewer result", doc_en)
        self.assertIn("真实审查结果", doc_zh)

        self.assertTrue((LAYOUT.release / "acceptance" / "team-run-b1-local-receipt.md").exists())
        self.assertTrue((LAYOUT.release / "acceptance" / "team-run-h3-local-receipt.md").exists())


if __name__ == "__main__":
    unittest.main()
