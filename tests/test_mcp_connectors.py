from __future__ import annotations

import contextlib
import io
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import bridges.mcp_connectors as mcp_connectors_module
from bridges.command_runtime import current_python_command
from bridges.mcp_connectors import MCPConnector
from bridges.provider_config import set_provider_value
from scripts import mcp_scholarly_search

from tests._isolation import isolate_provider as setUpModule


REPO_ROOT = Path(__file__).resolve().parents[1]
FIXTURES_DIR = REPO_ROOT / "tests" / "fixtures"


class MCPConnectorTests(unittest.TestCase):
    def setUp(self) -> None:
        super().setUp()
        self.connector = MCPConnector()

    def test_resolve_provider_prefers_env_override(self) -> None:
        script_path = REPO_ROOT / "scripts" / "mcp_scholarly_search.py"
        with mock.patch.dict(
            os.environ,
            {"RESEARCH_MCP_SCHOLARLY_SEARCH_CMD": current_python_command(str(script_path))},
            clear=False,
        ):
            resolution = self.connector.resolve_provider("scholarly-search")

        self.assertEqual(resolution.source, "env_override")
        self.assertIn(str(script_path), resolution.command or "")
        self.assertEqual(resolution.native_script, str(script_path))

    def test_resolve_provider_detects_builtin(self) -> None:
        with mock.patch.dict(os.environ, {}, clear=False):
            resolution = self.connector.resolve_provider("metadata-registry")

        self.assertEqual(resolution.source, "builtin")
        self.assertTrue((resolution.native_script or "").endswith("mcp_metadata_registry.py"))

    def test_resolve_provider_detects_builtin_from_installed_package_with_checkout_cwd(self) -> None:
        installed_file = "/tmp/site-packages/qiongli/bridges/mcp_connectors.py"
        with (
            mock.patch.object(mcp_connectors_module, "__file__", installed_file),
            mock.patch.object(Path, "cwd", return_value=REPO_ROOT),
        ):
            resolution = self.connector.resolve_provider("metadata-registry")

        self.assertEqual(resolution.source, "builtin")
        self.assertEqual(
            resolution.native_script,
            str(REPO_ROOT / "scripts" / "mcp_metadata_registry.py"),
        )

    def test_resolve_provider_detects_external_slot(self) -> None:
        with mock.patch.dict(os.environ, {}, clear=False):
            resolution = self.connector.resolve_provider("extraction-store")

        self.assertEqual(resolution.source, "external_slot")
        self.assertEqual(resolution.command, None)

    def test_resolve_provider_detects_builtin_screening_tracker_stub(self) -> None:
        with mock.patch.dict(os.environ, {}, clear=False):
            resolution = self.connector.resolve_provider("screening-tracker")

        self.assertEqual(resolution.source, "builtin")
        self.assertTrue((resolution.native_script or "").endswith("mcp_screening_tracker.py"))

    def test_resolve_provider_detects_builtin_fulltext_stub(self) -> None:
        with mock.patch.dict(os.environ, {}, clear=False):
            resolution = self.connector.resolve_provider("fulltext-retrieval")

        self.assertEqual(resolution.source, "builtin")
        self.assertTrue((resolution.native_script or "").endswith("mcp_fulltext_retrieval.py"))

    def test_resolve_provider_no_longer_exposes_builtin_research_collab(self) -> None:
        with mock.patch.dict(os.environ, {}, clear=False):
            resolution = self.connector.resolve_provider("research-collab")

        self.assertEqual(resolution.source, "external_slot")
        self.assertIsNone(resolution.native_script)

    def test_builtin_scholarly_search_reports_provider_config(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            config_home = root / "config"
            with mock.patch.dict(os.environ, {"QIONGLI_CONFIG_HOME": str(config_home)}, clear=False):
                set_provider_value("openalex", "api-key", "openalex-key")
                set_provider_value("openalex", "email", "user@example.com")
                evidence = self.connector.collect("scholarly-search", {}, root)

        self.assertEqual(evidence.provider, "scholarly-search")
        self.assertEqual(evidence.status, "warning")
        self.assertEqual(evidence.data["provider_config"]["openalex"], "configured")
        self.assertEqual(evidence.data["provider_config"]["semantic_scholar"], "missing")
        self.assertEqual(evidence.data["capability_mode"], "provider_connected")

    def test_builtin_scholarly_search_reports_strategy_only_when_all_providers_disabled(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            config_home = root / "config"
            config_home.mkdir()
            (config_home / "providers.json").write_text(
                json.dumps(
                    {
                        "version": 1,
                        "providers": {
                            "openalex": {"enabled": False, "api_key": "disabled-canary"},
                            "arxiv": {"enabled": False},
                        },
                    }
                ),
                encoding="utf-8",
            )
            with mock.patch.dict(
                os.environ,
                {"QIONGLI_CONFIG_HOME": str(config_home)},
                clear=False,
            ):
                evidence = self.connector.collect("scholarly-search", {}, root)

        self.assertEqual(evidence.data["provider_config"]["openalex"], "configured")
        self.assertEqual(evidence.data["capability_mode"], "strategy_only")

    def test_builtin_scholarly_search_all_disabled_nonempty_query_never_uses_network(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            config_home = root / "config"
            config_home.mkdir()
            (config_home / "providers.json").write_text(
                json.dumps(
                    {
                        "version": 1,
                        "providers": {
                            "openalex": {"enabled": False, "api_key": "disabled-canary"},
                            "semantic_scholar": {
                                "enabled": False,
                                "api_key": "disabled-s2-canary",
                            },
                            "arxiv": {"enabled": False},
                        },
                    }
                ),
                encoding="utf-8",
            )
            network_search = mock.Mock(
                side_effect=AssertionError("disabled providers must remain offline")
            )
            with mock.patch.dict(
                os.environ,
                {"QIONGLI_CONFIG_HOME": str(config_home)},
                clear=True,
            ):
                output = mcp_scholarly_search.run_with_provider_config(
                    {"topic": "non-empty provider opt-out query"},
                    cwd=root,
                    search_fn=network_search,
                )

        self.assertEqual(output["status"], "warning")
        self.assertEqual(output["data"]["provider_mode"], "strategy_only")
        self.assertEqual(output["data"]["capability_mode"], "strategy_only")
        self.assertEqual(
            output["data"]["search_diagnostics"]["status_reason"],
            "no_active_providers",
        )
        network_search.assert_not_called()

    def test_builtin_scholarly_search_redacts_malformed_config_errors(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            config_home = root / "config-path-canary"
            config_home.mkdir()
            secret = "malformed-provider-secret-canary"
            (config_home / "providers.json").write_text(
                f"{{not-json {secret}",
                encoding="utf-8",
            )
            output = io.StringIO()
            payload = io.StringIO(json.dumps({"task_packet": {"topic": "governance"}}))
            with (
                mock.patch.dict(
                    os.environ,
                    {"QIONGLI_CONFIG_HOME": str(config_home)},
                    clear=True,
                ),
                mock.patch("sys.stdin", payload),
                contextlib.redirect_stdout(output),
            ):
                mcp_scholarly_search.main()

        response = json.loads(output.getvalue())
        rendered = json.dumps(response)
        self.assertEqual(response["status"], "error")
        self.assertEqual(response["summary"], "Scholarly search provider failed.")
        self.assertEqual(
            response["data"]["error"],
            "provider configuration or search execution failed",
        )
        self.assertNotIn(secret, rendered)
        self.assertNotIn(str(config_home), rendered)

    def test_direct_literature_provider_without_external_command_reports_adapter_scope(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            config_home = root / "config"
            with mock.patch.dict(
                os.environ,
                {"QIONGLI_CONFIG_HOME": str(config_home)},
                clear=False,
            ):
                set_provider_value("openalex", "api-key", "openalex-key")
                evidence = self.connector.collect("openalex", {"topic": "demo"}, root)

        self.assertEqual(evidence.provider, "openalex")
        self.assertEqual(evidence.status, "not_configured")
        self.assertIn("external command adapter", evidence.summary)
        self.assertIn("RESEARCH_MCP_OPENALEX_CMD", evidence.provenance)
        self.assertEqual(evidence.data["not_configured_scope"], "external_command_adapter")
        self.assertEqual(evidence.data["provider_config_status"], "configured")
        self.assertEqual(evidence.data["provider_config"]["openalex"], "configured")
        self.assertEqual(evidence.data["recommended_status_tool"], "qiongli_literature_status")
        self.assertEqual(evidence.data["recommended_search_tool"], "qiongli_literature_search")

    def test_collect_external_provider_executes_quoted_env_command_with_space_paths(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            workspace = root / "workspace with spaces"
            workspace.mkdir(parents=True)
            script = workspace / "screening stub.py"
            fixture = workspace / "screening fixture.json"
            fixture.write_text(
                json.dumps(
                    {
                        "status": "ok",
                        "summary": "screening stub ok",
                        "provenance": ["fixture://screening"],
                        "data": {"source": "fixture"},
                    }
                ),
                encoding="utf-8",
            )
            script.write_text(
                "from pathlib import Path\n"
                "import json\n"
                "import sys\n"
                "payload = json.loads(sys.stdin.read())\n"
                "response = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))\n"
                "response['data']['provider'] = payload.get('provider')\n"
                "response['data']['topic'] = payload.get('task_packet', {}).get('topic')\n"
                "print(json.dumps(response))\n",
                encoding="utf-8",
            )

            with mock.patch.dict(
                os.environ,
                {
                    "RESEARCH_MCP_SCREENING_TRACKER_CMD": current_python_command(
                        str(script),
                        str(fixture),
                    )
                },
                clear=False,
            ):
                evidence = self.connector.collect(
                    "screening-tracker",
                    {"topic": "demo-topic"},
                    workspace,
                )

        self.assertEqual(evidence.status, "ok")
        self.assertEqual(evidence.summary, "External MCP command completed.")
        self.assertEqual(evidence.provenance, ["RESEARCH_MCP_SCREENING_TRACKER_CMD"])
        self.assertEqual(evidence.data["source"], "fixture")
        self.assertEqual(evidence.data["provider"], "screening-tracker")
        self.assertEqual(evidence.data["topic"], "demo-topic")

    def test_collect_external_provider_does_not_inject_saved_provider_config_env(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            config_home = root / "config"
            workspace = root / "workspace"
            workspace.mkdir(parents=True)
            script = workspace / "provider env stub.py"
            script.write_text(
                "import json\n"
                "import os\n"
                "response = {\n"
                "    'status': 'ok',\n"
                "    'summary': 'provider env captured',\n"
                "    'data': {\n"
                "        'openalex_api_key': os.environ.get('OPENALEX_API_KEY'),\n"
                "        'openalex_email': os.environ.get('OPENALEX_EMAIL'),\n"
                "        's2_api_key': os.environ.get('S2_API_KEY'),\n"
                "        'qiongli_s2_api_key': os.environ.get('QIONGLI_SEMANTIC_SCHOLAR_API_KEY'),\n"
                "    },\n"
                "}\n"
                "print(json.dumps(response))\n",
                encoding="utf-8",
            )

            with mock.patch.dict(os.environ, {"QIONGLI_CONFIG_HOME": str(config_home)}, clear=False):
                set_provider_value("openalex", "api-key", "openalex-key")
                set_provider_value("openalex", "email", "user@example.com")
                set_provider_value("semantic-scholar", "api-key", "stored-key")

            with mock.patch.dict(
                os.environ,
                {
                    "QIONGLI_CONFIG_HOME": str(config_home),
                    "RESEARCH_MCP_SCREENING_TRACKER_CMD": current_python_command(str(script)),
                },
                clear=False,
            ):
                evidence = self.connector.collect("screening-tracker", {}, workspace)

        self.assertEqual(evidence.status, "ok")
        self.assertEqual(evidence.status, "ok")
        self.assertEqual(evidence.summary, "External MCP command completed.")
        self.assertEqual(evidence.data, {"openalex_email": None})

    def test_external_provider_does_not_inherit_unrelated_environment_or_stderr(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            script = root / "external adapter.py"
            script.write_text(
                "import os, sys\n"
                "sys.stderr.write(os.environ.get('UNRELATED_SECRET', 'missing'))\n"
                "raise SystemExit(7)\n",
                encoding="utf-8",
            )
            canary = "external-adapter-secret-canary"
            with mock.patch.dict(
                os.environ,
                {
                    "RESEARCH_MCP_EXTERNAL_ADAPTER_CMD": current_python_command(
                        str(script)
                    ),
                    "UNRELATED_SECRET": canary,
                },
                clear=False,
            ):
                evidence = self.connector.collect("external-adapter", {}, root)

        rendered = json.dumps(evidence.to_dict(), sort_keys=True)
        self.assertEqual(evidence.status, "error")
        self.assertNotIn(canary, rendered)

    def test_collect_external_provider_omits_persisted_disabled_credentials(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            config_home = root / "config"
            config_home.mkdir()
            workspace = root / "workspace"
            workspace.mkdir()
            (config_home / "providers.json").write_text(
                json.dumps(
                    {
                        "version": 1,
                        "providers": {
                            "semantic_scholar": {
                                "enabled": False,
                                "api_key": "disabled-secret-canary",
                            },
                            "arxiv": {"enabled": False},
                        },
                    }
                ),
                encoding="utf-8",
            )
            script = workspace / "disabled provider env stub.py"
            script.write_text(
                "import json\n"
                "import os\n"
                "print(json.dumps({\n"
                "    'status': 'ok',\n"
                "    'summary': 'disabled provider env captured',\n"
                "    'data': {\n"
                "        's2_api_key': os.environ.get('S2_API_KEY'),\n"
                "        'qiongli_s2_api_key': os.environ.get('QIONGLI_SEMANTIC_SCHOLAR_API_KEY'),\n"
                "    },\n"
                "}))\n",
                encoding="utf-8",
            )

            with mock.patch.dict(
                os.environ,
                {
                    "QIONGLI_CONFIG_HOME": str(config_home),
                    "RESEARCH_MCP_SCREENING_TRACKER_CMD": current_python_command(str(script)),
                },
                clear=True,
            ):
                evidence = self.connector.collect("screening-tracker", {}, workspace)

        self.assertEqual(evidence.status, "ok")
        self.assertNotIn("s2_api_key", evidence.data)
        self.assertNotIn("qiongli_s2_api_key", evidence.data)
        self.assertNotIn("disabled-secret-canary", json.dumps(evidence.data))

    def test_builtin_metadata_registry_normalizes_local_doi(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            project_root = root / "RESEARCH" / "demo-topic"
            project_root.mkdir(parents=True)
            bib = project_root / "bibliography.bib"
            bib.write_text(
                "@article{demo,\n  doi = {https://doi.org/10.1234/Example.5678}\n}\n",
                encoding="utf-8",
            )
            packet = {
                "topic": "demo-topic",
                "artifact_root": "RESEARCH/[topic]/",
                "required_outputs": ["bibliography.bib"],
            }

            evidence = self.connector.collect("metadata-registry", packet, root)

        self.assertEqual(evidence.status, "ok")
        self.assertIn("normalized 1 identifiers", evidence.summary.lower())
        self.assertEqual(evidence.data["identifier_count"], 1)
        self.assertEqual(evidence.data["record_count"], 1)
        self.assertEqual(evidence.data["identifiers"][0]["type"], "doi")
        self.assertEqual(evidence.data["identifiers"][0]["normalized"], "10.1234/example.5678")

    def test_builtin_metadata_registry_supports_json_and_note_sources_without_bib(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            project_root = root / "RESEARCH" / "demo-topic"
            notes_dir = project_root / "notes"
            notes_dir.mkdir(parents=True)
            (project_root / "references.json").write_text(
                json.dumps(
                    [
                        {
                            "id": "existing-json-id",
                            "title": "Platform Governance in Practice",
                            "author": [{"family": "Smith", "given": "Alex"}],
                            "issued": {"date-parts": [[2024]]},
                            "container-title": "Organization Science",
                            "DOI": "10.1000/platform-governance",
                            "URL": "https://example.com/platform-governance",
                        }
                    ]
                ),
                encoding="utf-8",
            )
            (notes_dir / "governance-note.md").write_text(
                "# Platform Governance in Practice\n\n"
                "## Metadata\n\n"
                "| Field | Value |\n"
                "|-------|-------|\n"
                "| **Authors** | Smith, Alex |\n"
                "| **Year** | 2024 |\n"
                "| **Venue** | Organization Science |\n"
                "| **DOI** | 10.1000/platform-governance |\n",
                encoding="utf-8",
            )
            packet = {
                "topic": "demo-topic",
                "artifact_root": "RESEARCH/[topic]/",
                "required_outputs": ["references.json", "notes/governance-note.md"],
            }

            evidence = self.connector.collect("metadata-registry", packet, root)

        self.assertEqual(evidence.status, "ok")
        self.assertEqual(evidence.data["record_count"], 1)
        self.assertTrue(evidence.data["reference_state"]["supports_non_bib_workflows"])
        self.assertEqual(evidence.data["reference_state"]["preferred_input_mode"], "references.json")
        self.assertEqual(evidence.data["records"][0]["citekey"], "smith2024platform")
        self.assertIn("csl_json", evidence.data["reference_state"]["source_formats"])

    def test_builtin_screening_tracker_derives_resume_checkpoints(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            project_root = root / "RESEARCH" / "demo-topic"
            screening_dir = project_root / "screening"
            screening_dir.mkdir(parents=True)
            (screening_dir / "title_abstract.md").write_text(
                "# Title/Abstract Screening\n\n"
                "| ID | Title | Include |\n"
                "|---|---|---|\n"
                "| 1 | Platform Governance in Practice | ✓ |\n",
                encoding="utf-8",
            )
            (project_root / "retrieval_manifest.csv").write_text(
                "record_id,citekey,doi,retrieval_status,version_label,source_provider,retrieved_at,fulltext_path,access_url,license,notes\n"
                "s2:1,smith2024platform,10.1000/platform-governance,not_retrieved:oa_candidate,,builtin_fulltext_stub,2026-03-25T00:00:00+00:00,,https://example.com/platform-governance.pdf,,Needs resolver\n",
                encoding="utf-8",
            )
            packet = {
                "topic": "demo-topic",
                "artifact_root": "RESEARCH/[topic]/",
                "required_outputs": ["screening/title_abstract.md", "retrieval_manifest.csv"],
            }

            evidence = self.connector.collect("screening-tracker", packet, root)

        self.assertEqual(evidence.provider, "screening-tracker")
        self.assertEqual(evidence.data["provider_mode"], "builtin_screening_checkpoint_stub")
        self.assertEqual(evidence.data["resume_state"]["bundle_status"], "in_progress")
        self.assertEqual(evidence.data["resume_state"]["pending_retrieval_records"], 1)
        self.assertTrue(
            any(
                item["step"] == "fulltext_retrieval"
                for item in evidence.data["resume_state"]["next_actions"]
            )
        )

    def test_builtin_metadata_registry_applies_external_enrichment_overlay(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            project_root = root / "RESEARCH" / "demo-topic"
            project_root.mkdir(parents=True)
            (project_root / "search_results.csv").write_text(
                "record_id,source,query_id,retrieved_at,title,authors,year,venue,doi,url,abstract\n"
                "s2:1,semantic_scholar,q1,2026-03-25T00:00:00+00:00,Platform Governance in Practice,\"Smith, Alex\",2024,,10.1000/platform-governance,https://example.com,\n",
                encoding="utf-8",
            )
            enrich_script = root / "metadata_enrich_stub.py"
            enrich_script.write_text(
                "import json, sys\n"
                "payload = json.loads(sys.stdin.read())\n"
                "records = payload.get('records', [])\n"
                "for record in records:\n"
                "    if record.get('doi') == '10.1000/platform-governance':\n"
                "        record['venue'] = 'Administrative Science Quarterly'\n"
                "        record['openalex_id'] = 'W1234567890'\n"
                "print(json.dumps({'status': 'ok', 'summary': 'overlay enriched 1 record', 'data': {'records': records}}))\n",
                encoding="utf-8",
            )
            packet = {
                "topic": "demo-topic",
                "artifact_root": "RESEARCH/[topic]/",
                "required_outputs": ["search_results.csv"],
            }

            with mock.patch.dict(
                os.environ,
                {
                    "RESEARCH_MCP_METADATA_REGISTRY_ENRICH_CMD": current_python_command(
                        str(enrich_script)
                    ),
                },
                clear=False,
            ):
                evidence = self.connector.collect("metadata-registry", packet, root)

        self.assertEqual(evidence.status, "ok")
        self.assertEqual(
            evidence.data["records"][0]["venue"],
            "Administrative Science Quarterly",
        )
        self.assertEqual(evidence.data["records"][0]["openalex_id"], "W1234567890")
        self.assertTrue(evidence.data["reference_state"]["external_enrichment"]["configured"])
        self.assertEqual(
            evidence.data["reference_state"]["external_enrichment"]["status"],
            "ok",
        )

    def test_builtin_metadata_registry_applies_recorded_openalex_fixture(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            project_root = root / "RESEARCH" / "demo-topic"
            project_root.mkdir(parents=True)
            (project_root / "search_results.csv").write_text(
                "record_id,source,query_id,retrieved_at,title,authors,year,venue,doi,url,abstract\n"
                "s2:1,semantic_scholar,q1,2026-03-25T00:00:00+00:00,Platform Governance Practice,\"Smith, Alex\",2024,Org Science,10.1000/platform-governance,https://example.com/platform-governance,\n",
                encoding="utf-8",
            )
            fixture_path = FIXTURES_DIR / "metadata_enrichment_openalex.json"
            enrich_script = root / "metadata_enrich_fixture.py"
            enrich_script.write_text(
                "from pathlib import Path\n"
                "import sys\n"
                "sys.stdout.write(Path(sys.argv[1]).read_text(encoding='utf-8'))\n",
                encoding="utf-8",
            )
            packet = {
                "topic": "demo-topic",
                "artifact_root": "RESEARCH/[topic]/",
                "required_outputs": ["search_results.csv"],
            }

            with mock.patch.dict(
                os.environ,
                {
                    "RESEARCH_MCP_METADATA_REGISTRY_ENRICH_CMD": current_python_command(
                        str(enrich_script),
                        str(fixture_path),
                    ),
                },
                clear=False,
            ):
                evidence = self.connector.collect("metadata-registry", packet, root)

        self.assertEqual(evidence.status, "ok")
        record = evidence.data["records"][0]
        self.assertEqual(record["title"], "Platform Governance in Practice")
        self.assertEqual(record["venue"], "Organization Science")
        self.assertEqual(record["field_provenance"]["title"]["provider"], "openalex")
        self.assertEqual(record["field_provenance"]["venue"]["provider"], "openalex")
        self.assertEqual(record["field_provenance"]["doi"]["provider"], "search_results")

    def test_builtin_metadata_registry_applies_recorded_crossref_fixture(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            project_root = root / "RESEARCH" / "demo-topic"
            project_root.mkdir(parents=True)
            (project_root / "search_results.csv").write_text(
                "record_id,source,query_id,retrieved_at,title,authors,year,venue,doi,url,abstract\n"
                "s2:1,semantic_scholar,q1,2026-03-25T00:00:00+00:00,Platform Governance in Practice,\"Smith, Alex\",2024,Org Science,10.1000/platform-governance,https://example.com/platform-governance,\n",
                encoding="utf-8",
            )
            fixture_path = FIXTURES_DIR / "metadata_enrichment_crossref.json"
            enrich_script = root / "metadata_enrich_fixture.py"
            enrich_script.write_text(
                "from pathlib import Path\n"
                "import sys\n"
                "sys.stdout.write(Path(sys.argv[1]).read_text(encoding='utf-8'))\n",
                encoding="utf-8",
            )
            packet = {
                "topic": "demo-topic",
                "artifact_root": "RESEARCH/[topic]/",
                "required_outputs": ["search_results.csv"],
            }

            with mock.patch.dict(
                os.environ,
                {
                    "RESEARCH_MCP_METADATA_REGISTRY_ENRICH_CMD": current_python_command(
                        str(enrich_script),
                        str(fixture_path),
                    ),
                },
                clear=False,
            ):
                evidence = self.connector.collect("metadata-registry", packet, root)

        self.assertEqual(evidence.status, "ok")
        self.assertTrue(evidence.data["reference_state"]["external_enrichment"]["configured"])
        self.assertEqual(
            evidence.data["reference_state"]["external_enrichment"]["applied_count"],
            1,
        )
        self.assertEqual(
            evidence.data["reference_state"]["external_enrichment"]["field_policy_version"],
            "openalex_core_crossref_structural_v1",
        )
        self.assertTrue(evidence.data["reference_state"]["external_enrichment"]["merge_trace"])
        record = evidence.data["records"][0]
        self.assertEqual(record["source_provider"], "crossref")
        self.assertEqual(record["volume"], "35")
        self.assertEqual(record["issue"], "2")
        self.assertEqual(record["pages"], "123-145")
        self.assertEqual(record["publisher"], "INFORMS")
        self.assertEqual(record["url"], "https://doi.org/10.1000/platform-governance")
        self.assertEqual(record["field_provenance"]["volume"]["provider"], "crossref")
        self.assertEqual(record["field_provenance"]["pages"]["provider"], "crossref")
        self.assertEqual(record["field_provenance"]["publisher"]["provider"], "crossref")
        self.assertEqual(record["field_provenance"]["doi"]["provider"], "search_results")

    def test_builtin_fulltext_retrieval_prepares_manifest_without_bib(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            project_root = root / "RESEARCH" / "demo-topic"
            project_root.mkdir(parents=True)
            (project_root / "search_results.csv").write_text(
                "record_id,source,query_id,retrieved_at,paper_id,title,authors,year,venue,doi,url,abstract,open_access_pdf_url\n"
                "s2:1,semantic_scholar,q1,2026-03-25T00:00:00+00:00,S2-1,Platform Governance in Practice,\"Smith, Alex\",2024,Organization Science,10.1000/platform-governance,https://example.com/landing,Abstract text,https://example.com/platform-governance.pdf\n",
                encoding="utf-8",
            )
            packet = {
                "topic": "demo-topic",
                "artifact_root": "RESEARCH/[topic]/",
                "required_outputs": ["search_results.csv"],
            }

            evidence = self.connector.collect("fulltext-retrieval", packet, root)

        self.assertEqual(evidence.status, "ok")
        self.assertEqual(evidence.data["provider_mode"], "builtin_fulltext_manifest_stub")
        self.assertEqual(
            evidence.data["resolution_bundle"]["default_mode"],
            "planning_stub_with_optional_overlay",
        )
        self.assertEqual(
            evidence.data["resolution_bundle"]["resolver_contract_version"],
            "resolver_manifest_overlay_v1",
        )
        self.assertEqual(evidence.data["record_count"], 1)
        self.assertEqual(
            evidence.data["retrieval_manifest"][0]["retrieval_status"],
            "not_retrieved:oa_candidate",
        )
        self.assertEqual(
            evidence.data["retrieval_manifest"][0]["source_provider"],
            "semantic_scholar_oa_candidate",
        )
        self.assertEqual(
            evidence.data["screening_full_text_rows"][0]["fulltext_status"],
            "not_retrieved:oa_candidate",
        )
        self.assertEqual(evidence.data["summary_counts"]["oa_candidates"], 1)

    def test_builtin_fulltext_retrieval_applies_external_resolution_overlay(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            project_root = root / "RESEARCH" / "demo-topic"
            (project_root / "fulltext").mkdir(parents=True)
            (project_root / "fulltext" / "platform-governance.pdf").write_bytes(b"%PDF-1.4\n")
            (project_root / "search_results.csv").write_text(
                "record_id,source,query_id,retrieved_at,paper_id,title,authors,year,venue,doi,url,abstract,open_access_pdf_url\n"
                "s2:1,semantic_scholar,q1,2026-03-25T00:00:00+00:00,S2-1,Platform Governance in Practice,\"Smith, Alex\",2024,Organization Science,10.1000/platform-governance,https://example.com/landing,Abstract text,https://example.com/platform-governance.pdf\n",
                encoding="utf-8",
            )
            fixture_path = FIXTURES_DIR / "fulltext_resolution_zotero.json"
            resolve_script = root / "fulltext_resolve_fixture.py"
            resolve_script.write_text(
                "from pathlib import Path\n"
                "import sys\n"
                "sys.stdout.write(Path(sys.argv[1]).read_text(encoding='utf-8'))\n",
                encoding="utf-8",
            )
            packet = {
                "topic": "demo-topic",
                "artifact_root": "RESEARCH/[topic]/",
                "required_outputs": ["search_results.csv"],
            }

            with mock.patch.dict(
                os.environ,
                {
                    "RESEARCH_MCP_FULLTEXT_RETRIEVAL_RESOLVE_CMD": current_python_command(
                        str(resolve_script),
                        str(fixture_path),
                    ),
                },
                clear=False,
            ):
                evidence = self.connector.collect("fulltext-retrieval", packet, root)

        self.assertEqual(evidence.status, "ok")
        self.assertEqual(evidence.data["provider_mode"], "builtin_fulltext_manifest_overlay")
        self.assertTrue(evidence.data["external_resolution"]["configured"])
        self.assertTrue(evidence.data["resolution_bundle"]["resolver_configured"])
        self.assertEqual(
            evidence.data["external_resolution"]["contract_version"],
            "resolver_manifest_overlay_v1",
        )
        self.assertTrue(evidence.data["external_resolution"]["merge_trace"])
        row = evidence.data["retrieval_manifest"][0]
        self.assertEqual(row["retrieval_status"], "retrieved_oa")
        self.assertEqual(row["source_provider"], "zotero")
        self.assertEqual(row["fulltext_path"], "fulltext/platform-governance.pdf")
        self.assertEqual(row["license"], "CC-BY-4.0")
        self.assertIn(
            "Candidate access URL identified locally",
            row["notes"],
        )
        self.assertIn("Resolved from Zotero attachment.", row["notes"])
        self.assertEqual(
            evidence.data["external_resolution"]["applied_count"],
            1,
        )
        self.assertIn(
            "zotero://select/library/items/ABC123",
            evidence.data["external_resolution"]["provenance"],
        )


if __name__ == "__main__":
    unittest.main()
