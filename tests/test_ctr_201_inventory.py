from __future__ import annotations

import copy
import hashlib
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

from tooling.scripts.validate_capability_contract import validate_instance
from tooling.scripts.validate_ctr_201_inventory import (
    DEFAULT_CLI_ARTIFACT,
    DEFAULT_CLI_RUNTIME_ARTIFACT,
    DEFAULT_CLI_RUNTIME_SCHEMA,
    DEFAULT_CLI_SCHEMA,
    DEFAULT_CONTENT_ARTIFACT,
    DEFAULT_CONTENT_SCHEMA,
    DEFAULT_ORCHESTRATOR_ARTIFACT,
    DEFAULT_ORCHESTRATOR_RUNTIME_ARTIFACT,
    DEFAULT_ORCHESTRATOR_RUNTIME_SCHEMA,
    DEFAULT_ORCHESTRATOR_SCHEMA,
    EXPECTED_CLI_SCHEMA_CANONICAL_SHA256,
    EXPECTED_CLI_RUNTIME_PAYLOAD_SHA256,
    EXPECTED_CLI_RUNTIME_SCHEMA_CANONICAL_SHA256,
    EXPECTED_CONTENT_PAYLOAD_SHA256,
    EXPECTED_CONTENT_SCHEMA_CANONICAL_SHA256,
    EXPECTED_ORCHESTRATOR_PAYLOAD_SHA256,
    EXPECTED_ORCHESTRATOR_RUNTIME_CASE_MANIFEST_SHA256,
    EXPECTED_ORCHESTRATOR_RUNTIME_PAYLOAD_SHA256,
    EXPECTED_ORCHESTRATOR_RUNTIME_SCHEMA_CANONICAL_SHA256,
    EXPECTED_ORCHESTRATOR_SCHEMA_CANONICAL_SHA256,
    ContentArtifactMismatch,
    InventoryConfigError,
    OrchestratorArtifactMismatch,
    _CLI_EXTRACTION_CACHE,
    _CONTENT_EXTRACTION_CACHE,
    _ORCHESTRATOR_EXTRACTION_CACHE,
    _accepted_cli_extraction_bytes,
    _accepted_content_extraction_bytes,
    _accepted_orchestrator_extraction_bytes,
    _canonical_json_bytes,
    _load_json_file,
    _validate_cli_artifact_semantics,
    _validate_cli_runtime_freeze,
    _validate_cli_static_semantics,
    _validate_content_artifact_semantics,
    _validate_content_materialization_contract,
    _validate_contract_and_target,
    _validate_orchestrator_artifact_semantics,
    _validate_orchestrator_runtime_freeze,
    _validate_orchestrator_static_contract,
    _validate_recursively_closed_schema,
    canonical_payload_sha256,
    is_canonical_repository_path,
    load_inventory_documents,
    main,
    validate_inventory,
)

from tests._isolation import isolate as setUpModule


REPO_ROOT = Path(__file__).resolve().parents[1]
DIGEST_BOUND_JSON_PATHS = (
    "tooling/migration/baselines/v1.19.0-beta.1/manifest.json",
    "tooling/migration/baselines/v1.19.0-beta.1/oracles/node-mcpb.json",
    "tooling/migration/baselines/v1.19.0-beta.1/oracles/python-full.json",
    "tooling/migration/baselines/v1.19.0-beta.1/oracles/rust-lite.json",
    "tooling/migration/ctr-201-orchestrator.json",
    "tooling/migration/ctr-201-orchestrator.schema.json",
    "tooling/migration/ctr-201-orchestrator-runtime.json",
    "tooling/migration/ctr-201-orchestrator-runtime.schema.json",
    "tooling/migration/ctr-201-content.json",
    "tooling/migration/ctr-201-content.schema.json",
    "tooling/migration/ctr-201-cli-runtime.json",
    "tooling/migration/ctr-201-cli-runtime.schema.json",
)


class Ctr201InventoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.record, cls.schema = load_inventory_documents(REPO_ROOT)
        cls.manifest = _load_json_file(
            REPO_ROOT,
            "tooling/migration/baselines/v1.19.0-beta.1/manifest.json",
            label="frozen A8 manifest",
        )
        cls.cli_artifact = _load_json_file(
            REPO_ROOT, DEFAULT_CLI_ARTIFACT, label="CLI child artifact"
        )
        cls.cli_schema = _load_json_file(
            REPO_ROOT, DEFAULT_CLI_SCHEMA, label="CLI child schema"
        )
        cls.cli_runtime_artifact = _load_json_file(
            REPO_ROOT,
            DEFAULT_CLI_RUNTIME_ARTIFACT,
            label="CLI runtime child artifact",
        )
        cls.cli_runtime_schema = _load_json_file(
            REPO_ROOT,
            DEFAULT_CLI_RUNTIME_SCHEMA,
            label="CLI runtime child schema",
        )
        cls.orchestrator_artifact = _load_json_file(
            REPO_ROOT,
            DEFAULT_ORCHESTRATOR_ARTIFACT,
            label="orchestrator child artifact",
        )
        cls.orchestrator_schema = _load_json_file(
            REPO_ROOT,
            DEFAULT_ORCHESTRATOR_SCHEMA,
            label="orchestrator child schema",
        )
        cls.orchestrator_runtime_artifact = _load_json_file(
            REPO_ROOT,
            DEFAULT_ORCHESTRATOR_RUNTIME_ARTIFACT,
            label="orchestrator runtime child artifact",
        )
        cls.orchestrator_runtime_schema = _load_json_file(
            REPO_ROOT,
            DEFAULT_ORCHESTRATOR_RUNTIME_SCHEMA,
            label="orchestrator runtime child schema",
        )
        cls.content_artifact = _load_json_file(
            REPO_ROOT,
            DEFAULT_CONTENT_ARTIFACT,
            label="content child artifact",
        )
        cls.content_schema = _load_json_file(
            REPO_ROOT,
            DEFAULT_CONTENT_SCHEMA,
            label="content child schema",
        )

    def _record(self) -> dict[str, object]:
        return copy.deepcopy(self.record)

    def _cli_record(self) -> dict[str, object]:
        return copy.deepcopy(self.cli_artifact)

    def _cli_runtime_record(self) -> dict[str, object]:
        return copy.deepcopy(self.cli_runtime_artifact)

    def _orchestrator_record(self) -> dict[str, object]:
        return copy.deepcopy(self.orchestrator_artifact)

    def _orchestrator_runtime_record(self) -> dict[str, object]:
        return copy.deepcopy(self.orchestrator_runtime_artifact)

    def _content_record(self) -> dict[str, object]:
        return copy.deepcopy(self.content_artifact)

    @staticmethod
    def _rehash(record: dict[str, object]) -> None:
        integrity = record["integrity"]
        assert isinstance(integrity, dict)
        integrity["payload_sha256"] = canonical_payload_sha256(record)

    def _validate_rehashed(self, record: dict[str, object]) -> list[str]:
        self._rehash(record)
        return validate_inventory(REPO_ROOT, record, self.schema)

    def _validate_cli_rehashed(self, artifact: dict[str, object]) -> list[str]:
        self._rehash(artifact)
        return _validate_cli_artifact_semantics(artifact)

    def _validate_orchestrator_rehashed(
        self, artifact: dict[str, object]
    ) -> list[str]:
        self._rehash(artifact)
        return _validate_orchestrator_artifact_semantics(artifact)

    def _validate_content_rehashed(
        self, artifact: dict[str, object]
    ) -> list[str]:
        self._rehash(artifact)
        return _validate_content_artifact_semantics(artifact)

    def test_inventory_matches_closed_schema_and_all_semantic_checks(self) -> None:
        self.assertEqual(validate_instance(self.record, self.schema), [])
        self.assertEqual(validate_inventory(REPO_ROOT, self.record, self.schema), [])
        self.assertEqual(self.record["status"], "complete")
        self.assertEqual(self.record["completion"]["ctr_201"], "complete")
        self.assertEqual(self.record["completion"]["fnd_202"], "not-implemented")
        self.assertTrue(self.record["completion"]["completion_ready"])

    def test_inventory_binds_exact_frozen_a8_and_contract_pilot_facts(self) -> None:
        source = self.record["frozen_source"]
        self.assertEqual(source["accepted_tag"], "v1.19.0-beta.1")
        self.assertEqual(
            source["accepted_commit"],
            "8d2e99866ce4c4efb8b3b5e0265c0c1f89a36b0f",
        )
        self.assertEqual(source["content_tree"]["file_count"], 377)
        contract = self.record["contract_v2"]
        self.assertEqual(
            (
                contract["status"],
                contract["canonical_tool_count"],
                contract["public_name_count"],
                contract["target_canonical_tool_count"],
                contract["target_public_name_count"],
            ),
            ("pilot", 6, 7, 23, 24),
        )

    def test_historical_contract_uses_a8_metadata_not_live_registry_bytes(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            errors = _validate_contract_and_target(
                Path(directory),
                self.record,
                self.manifest,
            )

        self.assertEqual(errors, [])

        mutated_manifest = copy.deepcopy(self.manifest)
        mcp_domain = next(
            domain for domain in mutated_manifest["domains"] if domain["id"] == "mcp"
        )
        registry_entry = next(
            item
            for item in mcp_domain["files"]
            if item["path"] == "content/mcp-contracts/v2/registry.json"
        )
        registry_entry["sha256"] = "0" * 64
        errors = _validate_contract_and_target(
            REPO_ROOT,
            self.record,
            mutated_manifest,
        )
        self.assertIn(
            "Contract v2 registry binding is absent from accepted A8 MCP metadata",
            errors,
        )

    def test_runtime_surfaces_and_node_only_legacy_names_are_exact(self) -> None:
        mcp = self.record["mcp"]
        self.assertEqual(
            [surface["oracle_id"] for surface in mcp["runtime_surfaces"]],
            ["node-mcpb", "python-full", "rust-lite"],
        )
        self.assertEqual(
            [surface["public_name_count"] for surface in mcp["runtime_surfaces"]],
            [12, 22, 12],
        )
        self.assertEqual(len(mcp["target_public_names"]), 24)
        self.assertEqual(len(mcp["target_canonical_names"]), 23)
        self.assertEqual(
            [entry["public_name"] for entry in mcp["legacy_only"]],
            ["qiongli_zotero_search", "qiongli_zotero_upsert_references"],
        )
        self.assertTrue(
            all(entry["disposition"] == "pending-LEG-201" for entry in mcp["legacy_only"])
        )

    def test_cli_and_orchestrator_runtime_freezes_close_parent_inventory(self) -> None:
        self.assertEqual(self.record["cli"]["status"], "runtime-inventory-frozen")
        self.assertEqual(
            self.record["orchestrator"]["status"], "runtime-inventory-frozen"
        )
        self.assertEqual(
            self.record["cli"]["captured_oracle_cases"],
            ["python.cli-align", "python.installer-dry-run"],
        )
        self.assertEqual(self.record["cli"]["required_not_fully_captured"], [])
        self.assertIn(
            "python-full-dry-run-explicit-dispositions",
            self.record["cli"]["captured_scope"],
        )
        self.assertIn(
            "duo-mode-preview",
            self.record["orchestrator"]["captured_scope"],
        )
        self.assertEqual(
            self.record["orchestrator"]["required_not_fully_captured"], []
        )
        self.assertTrue(self.record["cli"]["completion_ready"])
        self.assertTrue(self.record["orchestrator"]["completion_ready"])
        self.assertTrue(self.record["content"]["completion_ready"])
        self.assertEqual(
            [profile["profile_id"] for profile in self.record["content"]["profiles"]],
            ["skill-only", "marketplace-lite", "full"],
        )
        self.assertEqual(
            self.record["content"]["materialization"]["status"],
            "content-materialization-captured",
        )
        self.assertEqual(
            self.record["content"]["materialization"]["published_archive_parity"],
            "not-captured",
        )
        self.assertEqual(
            self.record["content"]["materialization"]["rust_materializer"],
            "not-implemented",
        )

    def test_cli_child_schema_artifact_and_master_binding_are_exact(self) -> None:
        binding = self.record["cli"]["static_semantics"]
        coverage = self.cli_artifact["coverage"]
        self.assertEqual(validate_instance(self.cli_artifact, self.cli_schema), [])
        self.assertEqual(
            _validate_recursively_closed_schema(self.cli_schema, label="CLI child"), []
        )
        self.assertEqual(_validate_cli_artifact_semantics(self.cli_artifact), [])
        self.assertEqual(_validate_cli_static_semantics(REPO_ROOT, self.record), [])
        self.assertEqual(
            hashlib.sha256(_canonical_json_bytes(self.cli_schema)).hexdigest(),
            EXPECTED_CLI_SCHEMA_CANONICAL_SHA256,
        )
        self.assertEqual(binding["artifact_path"], DEFAULT_CLI_ARTIFACT)
        self.assertEqual(binding["schema_path"], DEFAULT_CLI_SCHEMA)
        self.assertEqual(
            binding["payload_sha256"],
            self.cli_artifact["integrity"]["payload_sha256"],
        )
        self.assertEqual(
            self.cli_artifact["capture_contract"]["ambient_dependency_policy"],
            "disabled-with-deny-use-stubs",
        )
        self.assertEqual(
            [root["subcommand_metadata"] for root in self.cli_artifact["parser_roots"]],
            [
                {"destination": "cmd", "required": True},
                {"destination": "cmd", "required": True},
            ],
        )
        self.assertEqual(
            (
                binding["canonical_command_path_count"],
                binding["public_command_path_count"],
                binding["console_entrypoint_count"],
                binding["argument_action_count"],
                binding["cwd_default_count"],
            ),
            (
                coverage["canonical_command_count"],
                coverage["public_command_count"],
                coverage["console_entrypoint_count"],
                coverage["argument_action_count"],
                coverage["cwd_default_count"],
            ),
        )

    def test_cli_runtime_child_schema_artifact_and_master_binding_are_exact(self) -> None:
        binding = self.record["cli"]["runtime_freeze"]
        coverage = self.cli_runtime_artifact["coverage"]
        self.assertEqual(
            validate_instance(self.cli_runtime_artifact, self.cli_runtime_schema), []
        )
        self.assertEqual(
            _validate_recursively_closed_schema(
                self.cli_runtime_schema, label="CLI runtime child"
            ),
            [],
        )
        self.assertEqual(_validate_cli_runtime_freeze(REPO_ROOT, self.record), [])
        self.assertEqual(
            hashlib.sha256(_canonical_json_bytes(self.cli_runtime_schema)).hexdigest(),
            EXPECTED_CLI_RUNTIME_SCHEMA_CANONICAL_SHA256,
        )
        self.assertEqual(binding["artifact_path"], DEFAULT_CLI_RUNTIME_ARTIFACT)
        self.assertEqual(binding["schema_path"], DEFAULT_CLI_RUNTIME_SCHEMA)
        self.assertEqual(
            binding["payload_sha256"], EXPECTED_CLI_RUNTIME_PAYLOAD_SHA256
        )
        self.assertEqual(
            binding["payload_sha256"],
            self.cli_runtime_artifact["integrity"]["payload_sha256"],
        )
        self.assertEqual(binding["public_command_path_count"], coverage["public_commands"])
        self.assertEqual(binding["case_count"], len(self.cli_runtime_artifact["cases"]))
        self.assertEqual(
            binding["formatted_help_observation_count"], coverage["help_observations"]
        )
        self.assertTrue(binding["capture_ready"])
        self.assertTrue(self.record["cli"]["completion_ready"])
        self.assertTrue(self.record["completion"]["completion_ready"])

    def test_cli_runtime_master_binding_tampering_fails_closed(self) -> None:
        record = self._record()
        record["cli"]["runtime_freeze"]["payload_sha256"] = "0" * 64
        self.assertEqual(
            _validate_cli_runtime_freeze(REPO_ROOT, record),
            ["CLI runtime-freeze master binding is invalid"],
        )

    def test_cli_child_preserves_static_only_completion_boundary(self) -> None:
        coverage = self.cli_artifact["coverage"]
        self.assertEqual(coverage["static_semantics"], "captured")
        for field in (
            "formatted_help_output",
            "json_output",
            "runtime_behavior_matrix",
            "exit_code_matrix",
            "dry_run_semantics",
            "error_matrix",
            "side_effect_matrix",
            "legacy_npm_compatibility_surface",
        ):
            self.assertEqual(coverage[field], "incomplete")
        self.assertEqual(coverage["ctr_201"], "in-progress")
        self.assertEqual(coverage["fnd_202"], "not-implemented")
        self.assertFalse(coverage["completion_ready"])

    def test_cli_child_exact_aliases_zero_argument_commands_and_counts(self) -> None:
        commands = self.cli_artifact["commands"]
        aliases = {
            tuple(command["path"]): tuple(command["aliases"])
            for command in commands
            if command["aliases"]
        }
        empty = {
            tuple(command["path"])
            for command in commands
            if not command["arguments"]
        }
        self.assertEqual(
            aliases,
            {
                ("qiongli", "self-update"): ("update",),
                ("qiongli", "remove"): ("uninstall", "delete"),
            },
        )
        self.assertEqual(
            empty,
            {
                ("qiongli", "provider"),
                ("qiongli", "guidance"),
                ("qiongli", "subject"),
                ("qiongli", "project"),
                ("qiongli", "mcp", "config"),
            },
        )
        self.assertEqual(len(commands), 46)
        self.assertEqual(sum(len(command["arguments"]) for command in commands), 164)

    def test_cli_child_loader_rejects_duplicate_nonfinite_and_surrogate_json(self) -> None:
        cases = {
            "duplicate": '{"value":1,"value":2}',
            "nan": '{"value":NaN}',
            "infinity": '{"value":Infinity}',
            "surrogate": '{"value":"\\ud800"}',
        }
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name, value in cases.items():
                with self.subTest(name=name):
                    path = root / f"{name}.json"
                    path.write_text(value, encoding="utf-8")
                    with self.assertRaises(InventoryConfigError):
                        _load_json_file(root, path.name, label="CLI child test")

    def test_cli_child_loader_rejects_symlinks_and_unsafe_repository_paths(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            target = root / "target.json"
            target.write_text("{}", encoding="utf-8")
            link = root / "link.json"
            try:
                link.symlink_to(target.name)
            except (OSError, NotImplementedError):
                pass
            else:
                with self.assertRaises(InventoryConfigError):
                    _load_json_file(root, link.name, label="CLI child test")

        for value in (
            "../escape.json",
            "nested//artifact.json",
            "C:/artifact.json",
            "CON/artifact.json",
            "nested./artifact.json.",
        ):
            with self.subTest(value=value):
                self.assertFalse(is_canonical_repository_path(value))

    def test_cli_child_rejects_recursive_schema_weakening(self) -> None:
        schema = copy.deepcopy(self.cli_schema)
        schema["$defs"]["argument"]["additionalProperties"] = True
        self.assertEqual(
            _validate_recursively_closed_schema(schema, label="CLI child"),
            ["CLI child schema must be recursively closed"],
        )

    def test_cli_child_rejects_integrity_and_master_binding_tampering(self) -> None:
        artifact = self._cli_record()
        artifact["commands"][0]["help"] = "changed without rehashing"
        self.assertIn(
            "CLI child canonical payload digest does not match",
            _validate_cli_artifact_semantics(artifact),
        )

        record = self._record()
        record["cli"]["static_semantics"]["schema_canonical_sha256"] = "0" * 64
        self.assertEqual(
            _validate_cli_static_semantics(REPO_ROOT, record),
            ["CLI static-semantics master binding is invalid"],
        )

    def test_cli_child_rejects_projected_path_alias_and_option_collisions(self) -> None:
        artifact = self._cli_record()
        artifact["commands"][1]["path"] = copy.deepcopy(
            artifact["commands"][0]["path"]
        )
        artifact["commands"][1]["segment"] = artifact["commands"][0]["segment"]
        errors = self._validate_cli_rehashed(artifact)
        self.assertIn("CLI child contains a duplicate canonical command path", errors)

        artifact = self._cli_record()
        artifact["commands"][0]["aliases"] = ["upgrade"]
        errors = self._validate_cli_rehashed(artifact)
        self.assertIn("CLI child contains a projected public command collision", errors)

        artifact = self._cli_record()
        command = next(
            item
            for item in artifact["commands"]
            if sum(bool(argument["option_strings"]) for argument in item["arguments"])
            >= 2
        )
        option_arguments = [
            argument for argument in command["arguments"] if argument["option_strings"]
        ]
        option_arguments[1]["option_strings"][0] = option_arguments[0]["option_strings"][0]
        errors = self._validate_cli_rehashed(artifact)
        self.assertIn("CLI child reuses an option string within a command", errors)

    def test_cli_child_rejects_root_delegate_action_and_ordinal_inconsistency(self) -> None:
        artifact = self._cli_record()
        mcp = next(
            command
            for command in artifact["commands"]
            if command["path"] == ["qiongli", "mcp"]
        )
        mcp["delegate"] = None
        errors = self._validate_cli_rehashed(artifact)
        self.assertIn("CLI child parser-root delegation is invalid", errors)

        artifact = self._cli_record()
        argument = next(
            argument
            for command in artifact["commands"]
            for argument in command["arguments"]
        )
        argument["action"] = "help"
        argument["destination"] = None
        errors = self._validate_cli_rehashed(artifact)
        self.assertIn("CLI child includes a non-callable argument action", errors)

        artifact = self._cli_record()
        artifact["commands"][0]["declaration_ordinal"] = 99
        errors = self._validate_cli_rehashed(artifact)
        self.assertIn(
            "CLI child command ordinals must be contiguous per parser root", errors
        )

    def test_cli_child_rejects_zero_argument_and_cwd_count_drift(self) -> None:
        artifact = self._cli_record()
        command = next(item for item in artifact["commands"] if item["arguments"])
        command["arguments"] = []
        errors = self._validate_cli_rehashed(artifact)
        self.assertIn("CLI child zero-argument command inventory is not exact", errors)
        self.assertIn("CLI child argument action count does not match", errors)

        artifact = self._cli_record()
        argument = next(
            argument
            for command in artifact["commands"]
            for argument in command["arguments"]
            if argument["default"] == {"kind": "context", "source": "cwd"}
        )
        argument["default"] = {"kind": "none"}
        errors = self._validate_cli_rehashed(artifact)
        self.assertIn("CLI child cwd-default count does not match", errors)

    def test_cli_child_redacts_machine_secret_and_callable_repr_canaries(self) -> None:
        canaries = (
            "/Users/private/hidden.json",
            "QIONGLI_CANARY_DO_NOT_ECHO_child",
            "<function hidden at 0xdeadbeef>",
        )
        expected = (
            "machine-local path",
            "secret-shaped data",
            "callable representation",
        )
        for canary, diagnostic in zip(canaries, expected, strict=True):
            with self.subTest(diagnostic=diagnostic):
                artifact = self._cli_record()
                artifact["commands"][0]["help"] = canary
                errors = self._validate_cli_rehashed(artifact)
                self.assertTrue(any(diagnostic in error for error in errors), errors)
                self.assertFalse(any(canary in error for error in errors))

    def test_cli_child_extraction_is_cached_and_compared_exactly(self) -> None:
        _CLI_EXTRACTION_CACHE.clear()
        try:
            with patch(
                "tooling.scripts.extract_ctr_201_cli_inventory.extract_cli_inventory",
                return_value=self.cli_artifact,
            ) as extractor:
                expected = _canonical_json_bytes(self.cli_artifact)
                self.assertEqual(_accepted_cli_extraction_bytes(REPO_ROOT), expected)
                self.assertEqual(_accepted_cli_extraction_bytes(REPO_ROOT), expected)
                extractor.assert_called_once_with(REPO_ROOT)
        finally:
            _CLI_EXTRACTION_CACHE.clear()

        with patch(
            "tooling.scripts.validate_ctr_201_inventory._accepted_cli_extraction_bytes",
            return_value=b"{}",
        ):
            self.assertEqual(
                _validate_cli_static_semantics(REPO_ROOT, self.record),
                ["CLI child artifact differs from accepted-source extraction"],
            )

    def test_cli_extraction_unavailable_is_redacted_exit_two(self) -> None:
        canary = "QIONGLI_CANARY_DO_NOT_ECHO_extractor"
        stdout = io.StringIO()
        with patch(
            "tooling.scripts.validate_ctr_201_inventory._accepted_cli_extraction_bytes",
            side_effect=InventoryConfigError(canary),
        ), redirect_stdout(stdout):
            self.assertEqual(main(["--root", str(REPO_ROOT), "--json"]), 2)
        output = stdout.getvalue()
        self.assertEqual(json.loads(output)["status"], "error")
        self.assertNotIn(canary, output)

    def test_orchestrator_child_schema_artifact_and_master_binding_are_exact(
        self,
    ) -> None:
        binding = self.record["orchestrator"]["static_contract"]
        coverage = self.orchestrator_artifact["coverage"]
        self.assertEqual(
            validate_instance(self.orchestrator_artifact, self.orchestrator_schema), []
        )
        self.assertEqual(
            _validate_recursively_closed_schema(
                self.orchestrator_schema, label="orchestrator child"
            ),
            [],
        )
        self.assertEqual(
            _validate_orchestrator_artifact_semantics(self.orchestrator_artifact), []
        )
        self.assertEqual(
            _validate_orchestrator_static_contract(REPO_ROOT, self.record), []
        )
        self.assertEqual(
            hashlib.sha256(_canonical_json_bytes(self.orchestrator_schema)).hexdigest(),
            EXPECTED_ORCHESTRATOR_SCHEMA_CANONICAL_SHA256,
        )
        self.assertEqual(binding["artifact_path"], DEFAULT_ORCHESTRATOR_ARTIFACT)
        self.assertEqual(binding["schema_path"], DEFAULT_ORCHESTRATOR_SCHEMA)
        self.assertEqual(
            binding["payload_sha256"], EXPECTED_ORCHESTRATOR_PAYLOAD_SHA256
        )
        for key in (
            "stage_count",
            "task_count",
            "required_dependency_edge_count",
            "runtime_agent_count",
            "functional_agent_count",
            "routing_skill_id_count",
            "logical_mcp_capability_count",
            "quality_gate_count",
            "declared_profile_count",
            "team_run_task_count",
            "worker_orchestration_task_count",
        ):
            self.assertEqual(binding[key], coverage[key])

    def test_orchestrator_child_rejects_schema_and_payload_tampering(self) -> None:
        schema = copy.deepcopy(self.orchestrator_schema)
        schema["properties"]["workflow"]["properties"]["tasks"]["items"][
            "additionalProperties"
        ] = True
        self.assertEqual(
            _validate_recursively_closed_schema(schema, label="orchestrator child"),
            ["orchestrator child schema must be recursively closed"],
        )

        artifact = self._orchestrator_record()
        artifact["workflow"]["tasks"][0]["title"] = "tampered-without-rehash"
        self.assertIn(
            "orchestrator child canonical payload digest does not match",
            _validate_orchestrator_artifact_semantics(artifact),
        )

        record = self._record()
        record["orchestrator"]["static_contract"]["payload_sha256"] = "0" * 64
        self.assertEqual(
            _validate_orchestrator_static_contract(REPO_ROOT, record),
            ["orchestrator static-contract master binding is invalid"],
        )

    def test_orchestrator_master_rejects_count_status_hash_and_path_drift(self) -> None:
        mutations = (
            ("task_count", 75),
            ("status", "complete"),
            ("schema_canonical_sha256", "0" * 64),
            ("artifact_path", "tooling/migration/wrong.json"),
        )
        for key, value in mutations:
            with self.subTest(key=key):
                record = self._record()
                record["orchestrator"]["static_contract"][key] = value
                self.assertEqual(
                    _validate_orchestrator_static_contract(REPO_ROOT, record),
                    ["orchestrator static-contract master binding is invalid"],
                )

    def test_orchestrator_child_rejects_task_key_reference_and_dag_drift(self) -> None:
        artifact = self._orchestrator_record()
        del artifact["workflow"]["tasks"][0]["purpose"]
        errors = self._validate_orchestrator_rehashed(artifact)
        self.assertIn("orchestrator child task key closure is invalid", errors)

        artifact = self._orchestrator_record()
        artifact["workflow"]["tasks"][0]["required_skills"] = ["unknown-skill"]
        errors = self._validate_orchestrator_rehashed(artifact)
        self.assertIn("orchestrator child task reference closure is invalid", errors)

        artifact = self._orchestrator_record()
        first = artifact["workflow"]["tasks"][0]
        first["dependencies"]["prerequisites_all"] = [first["task_id"]]
        errors = self._validate_orchestrator_rehashed(artifact)
        self.assertIn(
            "orchestrator child prerequisites_all graph is not a DAG", errors
        )

    def test_orchestrator_child_rejects_unsafe_and_unstable_values(self) -> None:
        canaries = (
            ("/Users/private/hidden", "machine-local path"),
            ("QIONGLI_CANARY_DO_NOT_ECHO_orchestrator", "secret-shaped data"),
            ("<function hidden at 0xdeadbeef>", "callable representation"),
        )
        for canary, diagnostic in canaries:
            with self.subTest(diagnostic=diagnostic):
                artifact = self._orchestrator_record()
                artifact["workflow"]["tasks"][0]["title"] = canary
                errors = self._validate_orchestrator_rehashed(artifact)
                self.assertTrue(any(diagnostic in error for error in errors), errors)
                self.assertFalse(any(canary in error for error in errors))

        artifact = self._orchestrator_record()
        artifact["workflow"]["tasks"][0]["outputs"][0] = "../escape.md"
        errors = self._validate_orchestrator_rehashed(artifact)
        self.assertIn(
            "orchestrator child contains a non-canonical portable path", errors
        )

        artifact = self._orchestrator_record()
        artifact["workflow"]["tasks"][0]["title"] = "\ud800"
        self.assertEqual(
            _validate_orchestrator_artifact_semantics(artifact),
            ["orchestrator child contains invalid Unicode scalar data"],
        )

        artifact = self._orchestrator_record()
        artifact["routing"]["team_runs"][0]["barrier"]["min_success_ratio"] = float(
            "nan"
        )
        self.assertEqual(
            _validate_orchestrator_artifact_semantics(artifact),
            ["orchestrator child contains invalid numeric data"],
        )

    def test_orchestrator_child_frozen_oracle_outcome_is_exact(self) -> None:
        oracle = self.orchestrator_artifact["oracle"]
        self.assertEqual(oracle["case_id"], "python.orchestration-preview")
        self.assertEqual(oracle["outcome"]["mode"], "task-run-preview")
        self.assertFalse(oracle["outcome"]["will_launch_agents"])
        self.assertFalse(oracle["task"]["run_agents"])
        self.assertFalse(oracle["filesystem_delta"]["writes_outside_sandbox"])

        artifact = self._orchestrator_record()
        artifact["oracle"]["outcome"]["will_launch_agents"] = True
        errors = self._validate_orchestrator_rehashed(artifact)
        self.assertIn("orchestrator child frozen oracle outcome is not exact", errors)

    def test_orchestrator_extraction_is_cached_and_compared_exactly(self) -> None:
        _ORCHESTRATOR_EXTRACTION_CACHE.clear()
        try:
            with patch(
                "tooling.scripts.extract_ctr_201_orchestrator_inventory."
                "extract_orchestrator_inventory",
                return_value=self.orchestrator_artifact,
            ) as extractor:
                expected = _canonical_json_bytes(self.orchestrator_artifact)
                self.assertEqual(
                    _accepted_orchestrator_extraction_bytes(REPO_ROOT), expected
                )
                self.assertEqual(
                    _accepted_orchestrator_extraction_bytes(REPO_ROOT), expected
                )
                extractor.assert_called_once_with(REPO_ROOT)
        finally:
            _ORCHESTRATOR_EXTRACTION_CACHE.clear()

        with patch(
            "tooling.scripts.validate_ctr_201_inventory."
            "_accepted_orchestrator_extraction_bytes",
            return_value=b"{}",
        ):
            self.assertEqual(
                _validate_orchestrator_static_contract(REPO_ROOT, self.record),
                [
                    "orchestrator child artifact differs from accepted-source "
                    "extraction"
                ],
            )

    def test_orchestrator_extractor_unavailable_and_mismatch_are_distinct(self) -> None:
        from tooling.scripts.extract_ctr_201_orchestrator_inventory import (
            ExtractorError as OrchestratorExtractorError,
            InventoryMismatch as OrchestratorInventoryMismatch,
        )

        canary = "QIONGLI_CANARY_DO_NOT_ECHO_orchestrator_extractor"
        _ORCHESTRATOR_EXTRACTION_CACHE.clear()
        try:
            with patch(
                "tooling.scripts.extract_ctr_201_orchestrator_inventory."
                "extract_orchestrator_inventory",
                side_effect=OrchestratorInventoryMismatch(canary),
            ):
                with self.assertRaises(OrchestratorArtifactMismatch):
                    _accepted_orchestrator_extraction_bytes(REPO_ROOT)
            with patch(
                "tooling.scripts.extract_ctr_201_orchestrator_inventory."
                "extract_orchestrator_inventory",
                side_effect=OrchestratorExtractorError(canary),
            ):
                with self.assertRaises(InventoryConfigError):
                    _accepted_orchestrator_extraction_bytes(REPO_ROOT)
        finally:
            _ORCHESTRATOR_EXTRACTION_CACHE.clear()

        stdout = io.StringIO()
        with patch(
            "tooling.scripts.validate_ctr_201_inventory."
            "_accepted_orchestrator_extraction_bytes",
            side_effect=OrchestratorArtifactMismatch(canary),
        ), redirect_stdout(stdout):
            self.assertEqual(main(["--root", str(REPO_ROOT), "--json"]), 1)
        mismatch_output = stdout.getvalue()
        self.assertEqual(json.loads(mismatch_output)["status"], "fail")
        self.assertNotIn(canary, mismatch_output)

        stdout = io.StringIO()
        with patch(
            "tooling.scripts.validate_ctr_201_inventory."
            "_accepted_orchestrator_extraction_bytes",
            side_effect=InventoryConfigError(canary),
        ), redirect_stdout(stdout):
            self.assertEqual(main(["--root", str(REPO_ROOT), "--json"]), 2)
        unavailable_output = stdout.getvalue()
        self.assertEqual(json.loads(unavailable_output)["status"], "error")
        self.assertNotIn(canary, unavailable_output)

    def test_orchestrator_runtime_child_schema_artifact_and_binding_are_exact(
        self,
    ) -> None:
        binding = self.record["orchestrator"]["runtime_freeze"]
        coverage = self.orchestrator_runtime_artifact["coverage"]
        integrity = self.orchestrator_runtime_artifact["integrity"]
        self.assertEqual(
            validate_instance(
                self.orchestrator_runtime_artifact,
                self.orchestrator_runtime_schema,
            ),
            [],
        )
        self.assertEqual(
            _validate_recursively_closed_schema(
                self.orchestrator_runtime_schema,
                label="orchestrator runtime child",
            ),
            [],
        )
        self.assertEqual(
            _validate_orchestrator_runtime_freeze(REPO_ROOT, self.record), []
        )
        self.assertEqual(
            hashlib.sha256(
                _canonical_json_bytes(self.orchestrator_runtime_schema)
            ).hexdigest(),
            EXPECTED_ORCHESTRATOR_RUNTIME_SCHEMA_CANONICAL_SHA256,
        )
        self.assertEqual(binding["artifact_path"], DEFAULT_ORCHESTRATOR_RUNTIME_ARTIFACT)
        self.assertEqual(binding["schema_path"], DEFAULT_ORCHESTRATOR_RUNTIME_SCHEMA)
        self.assertEqual(
            binding["payload_sha256"], EXPECTED_ORCHESTRATOR_RUNTIME_PAYLOAD_SHA256
        )
        self.assertEqual(
            binding["case_manifest_sha256"],
            EXPECTED_ORCHESTRATOR_RUNTIME_CASE_MANIFEST_SHA256,
        )
        self.assertEqual(binding["payload_sha256"], integrity["payload_sha256"])
        self.assertEqual(
            binding["case_manifest_sha256"], integrity["case_manifest_sha256"]
        )
        self.assertEqual(binding["case_count"], coverage["case_count"])
        self.assertEqual(
            binding["resolved_dimension_count"], coverage["resolved_dimension_count"]
        )
        self.assertEqual(
            binding["disposition_decision_count"],
            coverage["disposition_decision_count"],
        )
        self.assertEqual(coverage["ctr_201"], "complete")
        self.assertEqual(coverage["ctr_202"], "not-complete")
        self.assertEqual(coverage["fnd_202"], "not-implemented")
        self.assertEqual(coverage["rust_orchestrator"], "not-implemented")
        self.assertEqual(coverage["real_agent_runtime_parity"], "not-claimed")
        self.assertEqual(coverage["cross_platform_runtime_parity"], "not-claimed")

    def test_orchestrator_runtime_master_binding_mutations_fail_closed(self) -> None:
        mutations = (
            ("status", "complete"),
            ("artifact_path", "tooling/migration/wrong-runtime.json"),
            ("schema_canonical_sha256", "0" * 64),
            ("payload_sha256", "0" * 64),
            ("case_manifest_sha256", "0" * 64),
            ("case_count", 26),
            ("resolved_dimension_count", 5),
            ("disposition_decision_count", 4),
            ("capture_ready", False),
        )
        for key, value in mutations:
            with self.subTest(key=key):
                record = self._record()
                record["orchestrator"]["runtime_freeze"][key] = value
                self.assertEqual(
                    _validate_orchestrator_runtime_freeze(REPO_ROOT, record),
                    ["orchestrator runtime-freeze master binding is invalid"],
                )

    def test_orchestrator_runtime_child_source_and_integrity_mutations_fail_closed(
        self,
    ) -> None:
        real_loader = _load_json_file
        mutations = []

        source = self._orchestrator_runtime_record()
        source["source"]["accepted_commit"] = "0" * 40
        self._rehash(source)
        mutations.append(source)

        manifest_root = self._orchestrator_runtime_record()
        manifest_root["integrity"]["case_manifest_sha256"] = "0" * 64
        mutations.append(manifest_root)

        missing_case = self._orchestrator_runtime_record()
        missing_case["cases"] = missing_case["cases"][:-1]
        self._rehash(missing_case)
        mutations.append(missing_case)

        for index, mutation in enumerate(mutations):
            def loader(
                repo_root: Path,
                relative: str,
                *,
                label: str,
                _mutation: dict[str, object] = mutation,
            ) -> dict[str, object]:
                if relative == DEFAULT_ORCHESTRATOR_RUNTIME_ARTIFACT:
                    return _mutation
                return real_loader(repo_root, relative, label=label)

            with self.subTest(index=index), patch(
                "tooling.scripts.validate_ctr_201_inventory._load_json_file",
                side_effect=loader,
            ):
                errors = _validate_orchestrator_runtime_freeze(
                    REPO_ROOT, self.record
                )
                self.assertTrue(errors)
                self.assertIn(
                    "orchestrator runtime child semantic validation failed", errors
                )

    def test_orchestrator_runtime_master_rejects_synchronized_source_forgery(
        self,
    ) -> None:
        from tooling.scripts import (
            extract_ctr_201_orchestrator_runtime_inventory as runtime_extractor,
        )

        artifact = self._orchestrator_runtime_record()
        artifact["source"]["accepted_commit"] = "0" * 40
        self._rehash(artifact)
        real_loader = _load_json_file

        def loader(
            repo_root: Path, relative: str, *, label: str
        ) -> dict[str, object]:
            if relative == DEFAULT_ORCHESTRATOR_RUNTIME_ARTIFACT:
                return artifact
            return real_loader(repo_root, relative, label=label)

        with patch.object(
            runtime_extractor, "validate_runtime_artifact", return_value=None
        ), patch(
            "tooling.scripts.validate_ctr_201_inventory._load_json_file",
            side_effect=loader,
        ):
            errors = _validate_orchestrator_runtime_freeze(REPO_ROOT, self.record)
        self.assertIn(
            "orchestrator runtime child frozen-source binding is invalid", errors
        )

    def test_orchestrator_runtime_master_rejects_synchronized_case_forgery(
        self,
    ) -> None:
        from tooling.scripts import (
            extract_ctr_201_orchestrator_runtime_inventory as runtime_extractor,
        )

        artifact = self._orchestrator_runtime_record()
        first_case = artifact["cases"][0]
        first_case["operation"] = "forged accepted-source operation"
        first_case["case_sha256"] = runtime_extractor.canonical_case_sha256(
            first_case
        )
        artifact["integrity"]["case_manifest_sha256"] = (
            runtime_extractor.case_manifest_sha256(artifact["cases"])
        )
        self._rehash(artifact)
        real_loader = _load_json_file

        def loader(
            repo_root: Path, relative: str, *, label: str
        ) -> dict[str, object]:
            if relative == DEFAULT_ORCHESTRATOR_RUNTIME_ARTIFACT:
                return artifact
            return real_loader(repo_root, relative, label=label)

        with patch.object(
            runtime_extractor,
            "EXPECTED_PAYLOAD_SHA256",
            artifact["integrity"]["payload_sha256"],
        ), patch.object(
            runtime_extractor,
            "EXPECTED_CASE_MANIFEST_SHA256",
            artifact["integrity"]["case_manifest_sha256"],
        ), patch(
            "tooling.scripts.validate_ctr_201_inventory._load_json_file",
            side_effect=loader,
        ):
            errors = _validate_orchestrator_runtime_freeze(REPO_ROOT, self.record)
        self.assertIn(
            "orchestrator runtime child integrity does not match the master binding",
            errors,
        )

    def test_orchestrator_static_capture_does_not_overclaim_runtime_parity(self) -> None:
        parent = self.record["orchestrator"]
        coverage = self.orchestrator_artifact["coverage"]
        self.assertEqual(parent["status"], "runtime-inventory-frozen")
        self.assertTrue(parent["completion_ready"])
        self.assertEqual(parent["required_not_fully_captured"], [])
        self.assertEqual(
            parent["runtime_freeze"]["status"],
            "runtime-inventory-freeze-captured",
        )
        self.assertEqual(parent["static_contract"]["status"], "static-contract-captured")
        self.assertEqual(coverage["static_contract"], "captured")
        for field in (
            "runtime_behavior_matrix",
            "state_resume_behavior",
            "agent_launch_behavior",
            "solo_duo_triad_runtime_parity",
            "concurrency_timeout_cancellation",
            "failure_replay_behavior",
            "quality_gate_semantic_execution",
            "profile_override_runtime_behavior",
            "materialized_content_closure",
        ):
            self.assertEqual(coverage[field], "incomplete")
        self.assertEqual(coverage["plugin_marketplace_behavior"], "not-implemented")
        self.assertEqual(coverage["rust_orchestrator"], "not-implemented")
        self.assertEqual(coverage["ctr_201"], "in-progress")
        self.assertEqual(coverage["fnd_202"], "not-implemented")
        self.assertFalse(coverage["completion_ready"])

    def test_content_child_schema_artifact_and_master_binding_are_exact(self) -> None:
        binding = self.record["content"]["static_inventory"]
        coverage = self.content_artifact["coverage"]
        self.assertEqual(validate_instance(self.content_artifact, self.content_schema), [])
        self.assertEqual(
            _validate_recursively_closed_schema(
                self.content_schema, label="content child"
            ),
            [],
        )
        self.assertEqual(_validate_content_artifact_semantics(self.content_artifact), [])
        self.assertEqual(
            _validate_content_materialization_contract(
                REPO_ROOT,
                self.record,
                _load_json_file(
                    REPO_ROOT,
                    "tooling/migration/baselines/v1.19.0-beta.1/manifest.json",
                    label="manifest",
                ),
            ),
            [],
        )
        self.assertEqual(
            hashlib.sha256(_canonical_json_bytes(self.content_schema)).hexdigest(),
            EXPECTED_CONTENT_SCHEMA_CANONICAL_SHA256,
        )
        self.assertEqual(binding["artifact_path"], DEFAULT_CONTENT_ARTIFACT)
        self.assertEqual(binding["schema_path"], DEFAULT_CONTENT_SCHEMA)
        self.assertEqual(
            binding["payload_sha256"],
            self.content_artifact["integrity"]["payload_sha256"],
        )
        self.assertEqual(binding["payload_sha256"], EXPECTED_CONTENT_PAYLOAD_SHA256)
        for key, value in coverage.items():
            self.assertEqual(binding[key], value)

    def test_content_parent_profiles_bind_exact_source_and_output_trees(self) -> None:
        parent_profiles = self.record["content"]["profiles"]
        child_profiles = self.content_artifact["profiles"]
        self.assertEqual(
            [profile["profile_id"] for profile in parent_profiles],
            ["skill-only", "marketplace-lite", "full"],
        )
        self.assertEqual(parent_profiles[1]["aliases"], ["lite"])
        self.assertNotIn("lite", [profile["profile_id"] for profile in parent_profiles])
        for parent, child in zip(parent_profiles, child_profiles, strict=True):
            source = child["source_closure"]
            tree = child["materialized_tree"]
            origins = tree["origin_counts"]
            self.assertEqual(parent["profile_id"], child["profile_id"])
            self.assertEqual(parent["aliases"], child["aliases"])
            self.assertEqual(parent["variant_id"], child["variant_id"])
            self.assertEqual(parent["source_file_count"], source["file_count"])
            self.assertEqual(parent["materialized_file_count"], tree["file_count"])
            self.assertEqual(parent["materialized_total_bytes"], tree["total_bytes"])
            self.assertEqual(
                parent["expected_materialized_tree_sha256"], tree["tree_sha256"]
            )
            self.assertEqual(parent["identity_output_count"], origins["identity-copy"])
            self.assertEqual(
                parent["transformed_output_count"], origins["content-transform"]
            )
            self.assertEqual(
                parent["generated_output_count"], origins["generated-metadata"]
            )

    def test_content_child_rejects_payload_tree_and_path_tampering(self) -> None:
        artifact = self._content_record()
        artifact["profiles"].pop()
        errors = _validate_content_artifact_semantics(artifact)
        self.assertIn("content child profile inventory is invalid", errors)

        artifact = self._content_record()
        artifact["profiles"][0]["materialized_tree"]["entries"][0]["size_bytes"] += 1
        errors = self._validate_content_rehashed(artifact)
        self.assertIn("content child materialized tree summary is invalid", errors)

        artifact = self._content_record()
        entries = artifact["profiles"][0]["materialized_tree"]["entries"]
        entries[1]["path"] = entries[0]["path"].swapcase()
        errors = self._validate_content_rehashed(artifact)
        self.assertIn(
            "content child materialized paths are not unique and ordered", errors
        )

        artifact = self._content_record()
        artifact["profiles"][0]["materialized_tree"]["entries"][0]["path"] = (
            "../escape.md"
        )
        errors = self._validate_content_rehashed(artifact)
        self.assertTrue(
            any("non-canonical" in error for error in errors), errors
        )

        artifact = self._content_record()
        artifact["profiles"][0]["materialized_tree"]["entries"][0]["path"] = (
            "QIONGLI_CANARY_DO_NOT_ECHO_content"
        )
        errors = self._validate_content_rehashed(artifact)
        self.assertIn("content child contains forbidden secret-shaped data", errors)
        self.assertFalse(any("DO_NOT_ECHO_content" in error for error in errors))

    def test_content_master_rejects_status_hash_count_and_profile_drift(self) -> None:
        for mutate in (
            lambda binding: binding.__setitem__("status", "complete"),
            lambda binding: binding.__setitem__("payload_sha256", "0" * 64),
            lambda binding: binding.__setitem__("materialized_output_file_count", 864),
            lambda binding: binding.__setitem__("artifact_path", "../content.json"),
        ):
            with self.subTest(mutate=mutate):
                record = self._record()
                mutate(record["content"]["static_inventory"])
                errors = self._validate_rehashed(record)
                self.assertTrue(errors)

        record = self._record()
        record["content"]["profiles"][1]["profile_id"] = "lite"
        errors = self._validate_rehashed(record)
        self.assertTrue(errors)

    def test_content_extraction_is_cached_and_compared_exactly(self) -> None:
        _CONTENT_EXTRACTION_CACHE.clear()
        try:
            with patch(
                "tooling.scripts.extract_ctr_201_content_inventory."
                "extract_content_inventory",
                return_value=self.content_artifact,
            ) as extractor:
                expected = _canonical_json_bytes(self.content_artifact)
                self.assertEqual(_accepted_content_extraction_bytes(REPO_ROOT), expected)
                self.assertEqual(_accepted_content_extraction_bytes(REPO_ROOT), expected)
                extractor.assert_called_once_with(REPO_ROOT)
        finally:
            _CONTENT_EXTRACTION_CACHE.clear()

        with patch(
            "tooling.scripts.validate_ctr_201_inventory."
            "_accepted_content_extraction_bytes",
            return_value=b"{}",
        ):
            self.assertEqual(
                _validate_content_materialization_contract(
                    REPO_ROOT,
                    self.record,
                    _load_json_file(
                        REPO_ROOT,
                        "tooling/migration/baselines/v1.19.0-beta.1/manifest.json",
                        label="manifest",
                    ),
                ),
                ["content child artifact differs from accepted-source extraction"],
            )

    def test_content_extractor_unavailable_and_mismatch_are_distinct(self) -> None:
        from tooling.scripts.extract_ctr_201_content_inventory import (
            ExtractorError as ContentExtractorError,
            InventoryMismatch as ContentInventoryMismatch,
        )

        canary = "QIONGLI_CANARY_DO_NOT_ECHO_content_extractor"
        _CONTENT_EXTRACTION_CACHE.clear()
        try:
            with patch(
                "tooling.scripts.extract_ctr_201_content_inventory."
                "extract_content_inventory",
                side_effect=ContentInventoryMismatch(canary),
            ):
                with self.assertRaises(ContentArtifactMismatch):
                    _accepted_content_extraction_bytes(REPO_ROOT)
            with patch(
                "tooling.scripts.extract_ctr_201_content_inventory."
                "extract_content_inventory",
                side_effect=ContentExtractorError(canary),
            ):
                with self.assertRaises(InventoryConfigError):
                    _accepted_content_extraction_bytes(REPO_ROOT)
        finally:
            _CONTENT_EXTRACTION_CACHE.clear()

        stdout = io.StringIO()
        with patch(
            "tooling.scripts.validate_ctr_201_inventory."
            "_accepted_content_extraction_bytes",
            side_effect=ContentArtifactMismatch(canary),
        ), redirect_stdout(stdout):
            self.assertEqual(main(["--root", str(REPO_ROOT), "--json"]), 1)
        self.assertEqual(json.loads(stdout.getvalue())["status"], "fail")
        self.assertNotIn(canary, stdout.getvalue())

        stdout = io.StringIO()
        with patch(
            "tooling.scripts.validate_ctr_201_inventory."
            "_accepted_content_extraction_bytes",
            side_effect=InventoryConfigError(canary),
        ), redirect_stdout(stdout):
            self.assertEqual(main(["--root", str(REPO_ROOT), "--json"]), 2)
        self.assertEqual(json.loads(stdout.getvalue())["status"], "error")
        self.assertNotIn(canary, stdout.getvalue())

    def test_content_capture_does_not_overclaim_archive_or_runtime_parity(self) -> None:
        parent = self.record["content"]
        boundary = self.content_artifact["compatibility_boundary"]
        self.assertTrue(parent["completion_ready"])
        self.assertEqual(parent["materialization"]["published_archive_parity"], "not-captured")
        self.assertEqual(
            parent["materialization"]["extraction_network_sandbox"], "not-proven"
        )
        self.assertEqual(
            parent["materialization"]["extraction_filesystem_sandbox"],
            "python-audit-write-confined;host-read-isolation-not-proven;os-sandbox-not-proven",
        )
        self.assertEqual(parent["materialization"]["rust_materializer"], "not-implemented")
        self.assertFalse(boundary["a8_generated_tree_evidence"])
        self.assertEqual(boundary["published_archive_member_parity"], "not-captured")
        self.assertEqual(boundary["complete_plugin_wrapper_parity"], "not-captured")
        self.assertEqual(boundary["complete_native_binary_parity"], "not-captured")
        self.assertEqual(boundary["complete_subject_matrix_parity"], "not-captured")
        self.assertFalse(boundary["fnd_202_implemented"])
        self.assertEqual(boundary["extraction_network_sandbox"], "not-proven")
        self.assertEqual(
            boundary["extraction_filesystem_sandbox"],
            "python-audit-write-confined;host-read-isolation-not-proven;os-sandbox-not-proven",
        )

    def test_canonical_payload_hash_excludes_integrity_and_is_key_order_stable(self) -> None:
        expected = self.record["integrity"]["payload_sha256"]
        self.assertEqual(canonical_payload_sha256(self.record), expected)
        reordered = dict(reversed(list(self.record.items())))
        reordered_integrity = dict(reordered["integrity"])
        reordered_integrity["payload_sha256"] = "f" * 64
        reordered["integrity"] = reordered_integrity
        self.assertEqual(canonical_payload_sha256(reordered), expected)

    def test_rejects_frozen_manifest_tampering_even_with_recomputed_payload_hash(self) -> None:
        record = self._record()
        record["frozen_source"]["manifest_sha256"] = "a" * 64
        errors = self._validate_rehashed(record)
        self.assertTrue(any("accepted A8 digest" in error for error in errors), errors)

    def test_rejects_oracle_surface_tampering_even_with_recomputed_payload_hash(self) -> None:
        record = self._record()
        python_surface = record["mcp"]["runtime_surfaces"][1]
        python_surface["public_names"] = python_surface["public_names"][:-1]
        python_surface["public_name_count"] -= 1
        errors = self._validate_rehashed(record)
        self.assertTrue(any("python-full public MCP surface" in error for error in errors), errors)

    def test_rejects_fnd_202_completion_overclaim(self) -> None:
        record = self._record()
        record["completion"]["fnd_202"] = "implemented"
        errors = self._validate_rehashed(record)
        self.assertTrue(errors)
        self.assertIn("inventory record does not satisfy its closed schema", errors)

    def test_rejects_path_traversal_without_echoing_the_path(self) -> None:
        record = self._record()
        malicious = "tooling/migration/../../private/secret.json"
        record["frozen_source"]["manifest_path"] = malicious
        errors = self._validate_rehashed(record)
        self.assertTrue(errors)
        self.assertFalse(any(malicious in error for error in errors))

    def test_rejects_duplicate_public_name(self) -> None:
        record = self._record()
        names = record["mcp"]["target_public_names"]
        names.append(names[0])
        errors = self._validate_rehashed(record)
        self.assertTrue(errors)
        self.assertIn("inventory record does not satisfy its closed schema", errors)

    def test_rejects_duplicate_content_root_with_semantic_guard(self) -> None:
        record = self._record()
        roots = record["content"]["resource_roots"]
        roots[-1] = copy.deepcopy(roots[0])
        errors = self._validate_rehashed(record)
        self.assertTrue(
            any("resource roots" in error or "duplicate source" in error for error in errors),
            errors,
        )

    def test_rejects_payload_hash_tampering(self) -> None:
        record = self._record()
        record["integrity"]["payload_sha256"] = "0" * 64
        errors = validate_inventory(REPO_ROOT, record, self.schema)
        self.assertIn("inventory canonical payload digest does not match", errors)

    def test_rejects_schema_weakening(self) -> None:
        schema = copy.deepcopy(self.schema)
        schema["additionalProperties"] = True
        errors = validate_inventory(REPO_ROOT, self.record, schema)
        self.assertIn("inventory schema must be a closed object", errors)

    def test_rejects_nested_schema_weakening_and_extra_completion_claim(self) -> None:
        schema = copy.deepcopy(self.schema)
        schema["properties"]["completion"]["additionalProperties"] = True
        record = self._record()
        record["completion"]["native_mcp"] = "complete"
        self._rehash(record)

        errors = validate_inventory(REPO_ROOT, record, schema)
        self.assertIn("inventory schema canonical digest is invalid", errors)

    def test_loader_rejects_duplicate_json_keys(self) -> None:
        record_text = (
            REPO_ROOT / "tooling/migration/ctr-201-inventory.json"
        ).read_text(encoding="utf-8")
        duplicate = record_text.replace(
            '  "status": "complete",',
            '  "status": "in-progress",\n  "status": "complete",',
            1,
        )

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "record.json").write_text(duplicate, encoding="utf-8")
            (root / "schema.json").write_text(
                json.dumps(self.schema),
                encoding="utf-8",
            )
            with self.assertRaises(InventoryConfigError):
                load_inventory_documents(
                    root,
                    record_path="record.json",
                    schema_path="schema.json",
                )

    def test_rejects_escaped_lone_surrogate_without_crashing(self) -> None:
        record = self._record()
        record["cli"]["captured_scope"][0] = "\ud800"
        self.assertEqual(
            validate_inventory(REPO_ROOT, record, self.schema),
            ["inventory contains invalid Unicode scalar data"],
        )

        record_text = (
            REPO_ROOT / "tooling/migration/ctr-201-inventory.json"
        ).read_text(encoding="utf-8")
        escaped = record_text.replace(
            '"align-success-outcome"',
            '"\\ud800"',
            1,
        )
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "record.json").write_text(escaped, encoding="utf-8")
            (root / "schema.json").write_text(
                json.dumps(self.schema),
                encoding="utf-8",
            )
            with self.assertRaises(InventoryConfigError):
                load_inventory_documents(
                    root,
                    record_path="record.json",
                    schema_path="schema.json",
                )

    def test_cli_has_stable_zero_one_and_two_exit_codes(self) -> None:
        stdout = io.StringIO()
        with redirect_stdout(stdout):
            self.assertEqual(main(["--root", str(REPO_ROOT), "--json"]), 0)
        self.assertEqual(json.loads(stdout.getvalue())["status"], "pass")

        invalid = self._record()
        invalid["completion"]["fnd_202"] = "implemented"
        self._rehash(invalid)
        stdout = io.StringIO()
        with patch(
            "tooling.scripts.validate_ctr_201_inventory.load_inventory_documents",
            return_value=(invalid, self.schema),
        ), redirect_stdout(stdout):
            self.assertEqual(main(["--root", str(REPO_ROOT), "--json"]), 1)
        self.assertEqual(json.loads(stdout.getvalue())["status"], "fail")

        stdout = io.StringIO()
        with redirect_stdout(stdout):
            self.assertEqual(
                main(
                    [
                        "--root",
                        str(REPO_ROOT),
                        "--record",
                        "/Users/private/QIONGLI_CANARY_DO_NOT_ECHO.json",
                        "--json",
                    ]
                ),
                2,
            )
        output = stdout.getvalue()
        self.assertEqual(json.loads(output)["status"], "error")
        self.assertNotIn("QIONGLI_CANARY_DO_NOT_ECHO", output)
        self.assertNotIn("/Users/", output)

    def test_repository_entrypoint_does_not_depend_on_pythonpath(self) -> None:
        environment = os.environ.copy()
        environment.pop("PYTHONPATH", None)
        completed = subprocess.run(
            [
                sys.executable,
                str(REPO_ROOT / "scripts/validate_ctr_201_inventory.py"),
                "--json",
            ],
            cwd=Path.home(),
            env=environment,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )

        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertEqual(completed.stderr, "")
        self.assertEqual(json.loads(completed.stdout)["status"], "pass")

    def test_digest_bound_json_files_are_forced_to_lf_checkout(self) -> None:
        completed = subprocess.run(
            ["git", "-C", str(REPO_ROOT), "check-attr", "eol", "--", *DIGEST_BOUND_JSON_PATHS],
            cwd=Path.home(),
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )

        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertEqual(
            completed.stdout.splitlines(),
            [f"{path}: eol: lf" for path in DIGEST_BOUND_JSON_PATHS],
        )

    def test_validation_output_redacts_secret_shaped_record_values(self) -> None:
        record = self._record()
        canary = "QIONGLI_CANARY_DO_NOT_ECHO_semantic_inventory"
        record["cli"]["captured_scope"][0] = canary
        self._rehash(record)
        stdout = io.StringIO()
        with patch(
            "tooling.scripts.validate_ctr_201_inventory.load_inventory_documents",
            return_value=(record, self.schema),
        ), redirect_stdout(stdout):
            self.assertEqual(main(["--root", str(REPO_ROOT), "--json"]), 1)
        self.assertNotIn(canary, stdout.getvalue())

    def test_json_usage_error_is_redacted_and_json_only(self) -> None:
        canary = "QIONGLI_CANARY_DO_NOT_ECHO_argument"
        stdout = io.StringIO()
        stderr = io.StringIO()
        with redirect_stdout(stdout), redirect_stderr(stderr):
            self.assertEqual(main(["--json", f"--unknown={canary}"]), 2)

        payload = json.loads(stdout.getvalue())
        self.assertEqual(payload["status"], "error")
        self.assertEqual(payload["exit_code"], 2)
        self.assertEqual(stderr.getvalue(), "")
        self.assertNotIn(canary, stdout.getvalue())


if __name__ == "__main__":
    unittest.main()
