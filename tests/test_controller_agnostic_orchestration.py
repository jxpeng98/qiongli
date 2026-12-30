from __future__ import annotations

import argparse
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from qiongli.source_layout import RepoLayout
from typing import Any

from bridges.base_bridge import BridgeResponse
from bridges.mcp_connectors import MCPEvidence
from bridges.orchestrator import (
    CollaborationMode,
    ModelOrchestrator,
    RUNTIME_AGENT_CHOICES,
    _add_controller_agnostic_task_run_args,
)

from tests._isolation import isolate as setUpModule


REPO_ROOT = Path(__file__).resolve().parents[1]


class MetadataCaptureOrchestrator(ModelOrchestrator):
    def __init__(self) -> None:
        super().__init__(standards_dir=RepoLayout(REPO_ROOT).standards)
        self.runtime_calls: list[dict[str, Any]] = []

    def _runtime_preflight_error(
        self,
        agent_name: str,
        cwd: Path,
        runtime_options: dict[str, Any] | None = None,
    ) -> str | None:
        return None

    def _execute_runtime_agent(
        self,
        agent_name: str,
        prompt: str,
        cwd: Path,
        runtime_options: dict[str, Any] | None = None,
        profile_directive: str | None = None,
    ) -> BridgeResponse:
        stage = "other"
        if "Draft the task outputs for this canonical research workflow task." in prompt:
            stage = "draft"
        elif "Review the draft for this canonical research workflow task." in prompt:
            stage = "review"
        elif "Perform a third independent audit for this canonical research task." in prompt:
            stage = "triad"
        elif "You are revising a research workflow task draft based on review feedback." in prompt:
            stage = "revision"
        self.runtime_calls.append(
            {
                "agent": agent_name,
                "stage": stage,
                "prompt": prompt,
                "runtime_options": dict(runtime_options or {}),
                "profile_directive": profile_directive or "",
            }
        )
        return BridgeResponse(success=True, model=agent_name, content=f"{agent_name} ok")

    def _collect_mcp_evidence(
        self,
        task_packet: dict[str, Any],
        cwd: Path,
        strict: bool = False,
    ) -> tuple[list[MCPEvidence], list[str]]:
        return [MCPEvidence(provider="filesystem", status="ok", summary="mock")], []


class ControllerAgnosticOrchestrationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.project = Path(self.enterContext(tempfile.TemporaryDirectory()))

    def test_runtime_agent_choices_replace_gemini_with_antigravity(self) -> None:
        self.assertEqual(("codex", "claude", "antigravity"), RUNTIME_AGENT_CHOICES)

    def test_parser_accepts_controller_agnostic_task_run_metadata(self) -> None:
        parser = argparse.ArgumentParser()
        _add_controller_agnostic_task_run_args(parser)

        args = parser.parse_args(
            [
                "--execution-mode",
                "solo",
                "--controller",
                "claude",
                "--primary",
                "claude",
                "--reviewer",
                "codex",
                "--verifier",
                "antigravity",
                "--solo-role-gates",
                "strict",
            ]
        )

        self.assertEqual("solo", args.execution_mode)
        self.assertEqual("claude", args.controller)
        self.assertEqual("claude", args.primary_agent)
        self.assertEqual("codex", args.review_agent)
        self.assertEqual("antigravity", args.verifier_agent)
        self.assertEqual("strict", args.solo_role_gates)

        with self.assertRaises(SystemExit):
            parser.parse_args(["--controller", "gemini"])

    def test_triad_uses_antigravity_as_distinct_third_runtime(self) -> None:
        orchestrator = MetadataCaptureOrchestrator()

        result = orchestrator.task_run(
            task_id="F3",
            paper_type="empirical",
            topic="controller-triad",
            cwd=self.project,
            execution_mode="triad",
            controller="codex",
            primary_agent="codex",
            review_agent="claude",
            skip_validation=True,
            triad=True,
            max_revision_rounds=0,
        )

        triad_agents = [
            call["agent"]
            for call in orchestrator.runtime_calls
            if call["stage"] == "triad"
        ]
        self.assertEqual(["antigravity"], triad_agents)
        self.assertIn("antigravity", result.merged_analysis)
        self.assertNotIn("gemini", {call["agent"] for call in orchestrator.runtime_calls})

    def test_role_mode_accepts_antigravity_task(self) -> None:
        completed = subprocess.run(
            [
                sys.executable,
                "-m",
                "bridges.orchestrator",
                "role",
                "--help",
            ],
            cwd=self.project,
            capture_output=True,
            text=True,
            check=False,
        )

        self.assertEqual(0, completed.returncode, completed.stderr)
        self.assertIn("--antigravity-task", completed.stdout)

    def test_role_mode_routes_antigravity_task(self) -> None:
        orchestrator = MetadataCaptureOrchestrator()

        result = orchestrator.execute(
            mode=CollaborationMode.ROLE_BASED,
            cwd=self.project,
            codex_task="Check code.",
            claude_task="Check prose.",
            antigravity_task="Run independent audit.",
        )

        self.assertEqual(
            ["codex", "claude", "antigravity"],
            [call["agent"] for call in orchestrator.runtime_calls],
        )
        self.assertIn("## Antigravity Output", result.merged_analysis)
        self.assertTrue(result.antigravity_response and result.antigravity_response.success)

    def test_task_run_uses_controller_runtime_overrides_for_draft_and_review(self) -> None:
        orchestrator = MetadataCaptureOrchestrator()

        result = orchestrator.task_run(
            task_id="F3",
            paper_type="empirical",
            topic="controller-metadata",
            cwd=self.project,
            execution_mode="duo",
            controller="codex",
            primary_agent="codex",
            review_agent="claude",
            verifier_agent="codex",
            solo_role_gates="standard",
            skip_validation=True,
        )

        packet = result.data["task_packet"]
        self.assertEqual("duo", packet["execution_mode"])
        self.assertEqual("codex", packet["controller"])
        self.assertEqual("codex", packet["primary_agent"])
        self.assertEqual("claude", packet["review_agent"])
        self.assertEqual("codex", packet["verifier_agent"])
        self.assertEqual("standard", packet["solo_role_gates"])
        self.assertEqual(
            {
                "execution_mode": "duo",
                "controller": "codex",
                "primary_agent": "codex",
                "review_agent": "claude",
                "verifier_agent": "codex",
                "solo_role_gates": "standard",
            },
            packet["controller_metadata"],
        )
        self.assertEqual(
            {
                "primary_agent": "codex",
                "review_agent": "claude",
                "fallback_agent": "antigravity",
            },
            packet["runtime_plan"],
        )

        draft_agents = [
            call["agent"]
            for call in orchestrator.runtime_calls
            if call["stage"] == "draft"
        ]
        review_agents = [
            call["agent"]
            for call in orchestrator.runtime_calls
            if call["stage"] == "review"
        ]
        self.assertEqual(["codex"], draft_agents)
        self.assertTrue(review_agents)
        self.assertEqual("claude", review_agents[0])
        self.assertIn(
            "Controller runtime override: draft=codex, review=claude.",
            result.merged_analysis,
        )

    def test_controller_runtime_override_falls_back_when_declared_agent_unavailable(self) -> None:
        class CodexUnavailableOrchestrator(MetadataCaptureOrchestrator):
            def _runtime_preflight_error(
                self,
                agent_name: str,
                cwd: Path,
                runtime_options: dict[str, Any] | None = None,
            ) -> str | None:
                if agent_name == "codex":
                    return "codex CLI not found in PATH. Please install it first."
                return None

        orchestrator = CodexUnavailableOrchestrator()

        result = orchestrator.task_run(
            task_id="F3",
            paper_type="empirical",
            topic="controller-fallback",
            cwd=self.project,
            execution_mode="duo",
            controller="codex",
            primary_agent="codex",
            review_agent="claude",
            skip_validation=True,
        )
        packet = result.data["task_packet"]
        self.assertEqual(
            {
                "primary_agent": "codex",
                "review_agent": "claude",
                "fallback_agent": "antigravity",
            },
            packet["runtime_plan"],
        )

        draft_agents = [
            call["agent"]
            for call in orchestrator.runtime_calls
            if call["stage"] == "draft"
        ]
        self.assertEqual(["antigravity"], draft_agents)
        self.assertIn("Runtime agent 'codex' unavailable:", result.merged_analysis)
        self.assertIn(
            "Runtime routed agent 'codex' to 'antigravity'.",
            result.merged_analysis,
        )


if __name__ == "__main__":
    unittest.main()
