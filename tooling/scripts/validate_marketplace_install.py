#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
import re
import stat
import subprocess
import sys
import tarfile
import tempfile
import warnings
import zipfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
PYTHON_SOURCE_ROOT = REPO_ROOT / "packages" / "python-qiongli" / "src"
for import_root in (PYTHON_SOURCE_ROOT, REPO_ROOT):
    if str(import_root) not in sys.path:
        sys.path.insert(0, str(import_root))

from build_plugin_artifacts import _desktop_subjects, _is_prerelease_tag, _marketplace_subjects, build_artifacts
from qiongli.platform_targets import (
    PlatformTarget,
    load_platform_targets,
    missing_required_paths,
    present_forbidden_paths,
    plugin_manifest_platform,
)
from qiongli.source_layout import RepoLayout
from tooling.scripts.desktop_skill import DESKTOP_SKILL_FILE_BUDGET as CLAUDE_DESKTOP_FILE_BUDGET
from tooling.scripts.build_lite_mcp import (
    TARGETS as LITE_MCP_TARGETS,
    TARGET_IDENTITY_FILENAME,
    current_host_target,
    target_architecture,
    target_platform,
)


PLUGIN_NAME = "qiongli"
NEXT_PLUGIN_NAME = "qiongli-next"
SKILL_DIR_NAME = "qiongli-workflow"
SKILL_NAME = "qiongli"
NEXT_SKILL_NAME = "qiongli-next"
MCP_SERVER_NAME = "qiongli"
NEXT_MCP_SERVER_NAME = "qiongli-next"
LITE_MCP_BIN_NAME = "qiongli-literature-provider"
LITE_TOOL_SMOKE_FIXTURE_RELATIVE = (
    Path("content") / "mcp-contracts" / "fixtures" / "lite-tool-smoke-calls.json"
)
DEFAULT_LITE_TOOL_SMOKE_FIXTURE = REPO_ROOT / LITE_TOOL_SMOKE_FIXTURE_RELATIVE
MCP_LAUNCH_REQUIRED_TOOLS = {
    "qiongli_literature_status",
    "qiongli_literature_search",
    "qiongli_task_plan",
}
FORBIDDEN_MARKETPLACE_MCP_COMMANDS = {
    "node",
    "npm",
    "npx",
    "python",
    "python3",
    "pip",
    "pip3",
    "qiongli",
    "sh",
    "bash",
    "zsh",
    "cmd",
    "powershell",
    "pwsh",
}


def _read_json(path: Path) -> dict[str, object]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"{path} must contain a JSON object")
    return data


def _assert_root_plugin_manifest(plugin_root: Path, expected_plugin_name: str) -> None:
    manifest_path = plugin_root / "plugin.json"
    manifest = _read_json(manifest_path)
    if manifest != {"name": expected_plugin_name}:
        raise ValueError(f"{manifest_path} expected {{'name': {expected_plugin_name!r}}}, found {manifest}")


def _mcp_server_name_for_plugin(plugin_name: str) -> str:
    return NEXT_MCP_SERVER_NAME if plugin_name == NEXT_PLUGIN_NAME else MCP_SERVER_NAME


def _extract_single_root(artifact: Path, dest: Path) -> Path:
    with tarfile.open(artifact, "r:gz") as tar:
        tar.extractall(dest, filter="data")
    roots = [item for item in dest.iterdir() if item.is_dir()]
    if len(roots) != 1:
        raise ValueError(f"{artifact} should extract to one top-level directory, found {len(roots)}")
    return roots[0]


def _extract_single_zip_root(artifact: Path, dest: Path) -> Path:
    with zipfile.ZipFile(artifact) as archive:
        for info in archive.infolist():
            archive.extract(info, dest)
            mode = info.external_attr >> 16
            if mode:
                extracted = dest / info.filename
                if extracted.exists():
                    extracted.chmod(mode)
    roots = [item for item in dest.iterdir() if item.is_dir()]
    if len(roots) != 1:
        raise ValueError(f"{artifact} should extract to one top-level directory, found {len(roots)}")
    return roots[0]


def _extract_marketplace_root(artifact: Path, dest: Path) -> Path:
    if artifact.suffix == ".zip":
        return _extract_single_zip_root(artifact, dest)
    return _extract_single_root(artifact, dest)


def _assert_claude_desktop_zip_budget(artifact: Path, subject: str, *, skill_name: str = SKILL_NAME) -> int:
    with zipfile.ZipFile(artifact) as archive:
        file_names = [name for name in archive.namelist() if not name.endswith("/")]

    if len(file_names) > CLAUDE_DESKTOP_FILE_BUDGET:
        raise ValueError(
            f"{artifact} contains {len(file_names)} files; "
            f"Claude Desktop upload budget is {CLAUDE_DESKTOP_FILE_BUDGET}"
        )

    if subject == "core":
        detailed_skill_specs = [
            name
            for name in file_names
            if name.startswith(f"{skill_name}/skills/")
            and name != f"{skill_name}/skills/registry.yaml"
            and name.endswith(".md")
        ]
        if detailed_skill_specs:
            raise ValueError(
                f"{artifact} includes detailed skill specs that should be omitted from the core Desktop ZIP: "
                + ", ".join(detailed_skill_specs[:5])
            )

    return len(file_names)


def _assert_file(path: Path, label: str) -> None:
    if not path.is_file():
        raise ValueError(f"missing {label}: {path}")


def _assert_dir(path: Path, label: str) -> None:
    if not path.is_dir():
        raise ValueError(f"missing {label}: {path}")


def _assert_skill_invocation(
    skill_root: Path,
    expected_repo_tag: str,
    *,
    skill_name: str = SKILL_NAME,
) -> list[str]:
    _assert_file(skill_root / "SKILL.md", "skill entrypoint")
    _assert_file(skill_root / "VERSION", "skill version")
    _assert_file(skill_root / "skills" / "registry.yaml", "skill registry")
    _assert_dir(skill_root / "workflows", "workflow directory")

    skill_text = (skill_root / "SKILL.md").read_text(encoding="utf-8")
    if f"name: {skill_name}" not in skill_text:
        raise ValueError(f"{skill_root / 'SKILL.md'} must declare name: {skill_name}")

    actual_version = (skill_root / "VERSION").read_text(encoding="utf-8").strip()
    if actual_version != expected_repo_tag:
        raise ValueError(f"{skill_root / 'VERSION'} expected {expected_repo_tag}, found {actual_version}")

    workflow_names = sorted(path.name for path in (skill_root / "workflows").glob("*.md"))
    if not workflow_names:
        raise ValueError(f"{skill_root / 'workflows'} must contain invokable workflows")
    return workflow_names


def _assert_subject_marker(skill_root: Path, expected_subject: str) -> None:
    actual_subject = (skill_root / "SUBJECT").read_text(encoding="utf-8").strip()
    if actual_subject != expected_subject:
        raise ValueError(f"{skill_root / 'SUBJECT'} expected {expected_subject}, found {actual_subject}")


def _assert_subject_manifest(
    skill_root: Path,
    expected_subject: str,
    expected_coverage: str,
    expected_layers: list[str] | None = None,
) -> None:
    manifest_path = skill_root / "SUBJECT_MANIFEST.json"
    manifest = _read_json(manifest_path)
    if manifest.get("subject") != expected_subject:
        raise ValueError(f"{manifest_path} expected subject {expected_subject}, found {manifest.get('subject')}")
    if manifest.get("coverage") != expected_coverage:
        raise ValueError(f"{manifest_path} expected coverage {expected_coverage}, found {manifest.get('coverage')}")
    if expected_layers is not None and manifest.get("layers") != expected_layers:
        raise ValueError(f"{manifest_path} expected layers {expected_layers}, found {manifest.get('layers')}")


def _load_registry_ids(skill_root: Path) -> set[str]:
    registry_text = (skill_root / "skills" / "registry.yaml").read_text(encoding="utf-8")
    ids = {
        match.group(1).strip()
        for match in re.finditer(r"(?m)^\s*-?\s*id:\s*[\"']?([^\"'\n#]+)", registry_text)
    }
    if not ids:
        raise ValueError(f"{skill_root / 'skills' / 'registry.yaml'} must contain registry ids")
    return ids


def _has_pyyaml() -> bool:
    return importlib.util.find_spec("yaml") is not None


def _assert_core_desktop_package(skill_root: Path) -> None:
    _assert_subject_marker(skill_root, "core")
    _assert_subject_manifest(skill_root, "core", "focused")
    if (skill_root / "skills" / "A_framing" / "question-refiner.md").exists():
        raise ValueError("core Desktop ZIP must remain slim and omit detailed generic skill specs")


def _assert_focused_desktop_package(skill_root: Path, subject: str) -> None:
    _assert_subject_marker(skill_root, subject)
    _assert_subject_manifest(skill_root, subject, "focused")


def _assert_economics_desktop_package(skill_root: Path) -> None:
    _assert_subject_marker(skill_root, "economics")
    _assert_subject_manifest(skill_root, "economics", "focused")
    registry_ids = _load_registry_ids(skill_root)
    expected_ids = {"econ-identification-auditor", "stats-engine", "manuscript-architect"}
    if _has_pyyaml():
        # The scenario catalog uses this owner for citation and library operations.
        expected_ids.add("citation-formatter")
    for expected in sorted(expected_ids):
        if expected not in registry_ids:
            raise ValueError(f"economics registry missing selected skill: {expected}")
    for excluded in ("prisma-checker", "beamer-builder", "ai-fingerprint-scanner"):
        if excluded in registry_ids:
            raise ValueError(f"economics registry includes unselected generic skill: {excluded}")

    domain_root = skill_root / "skills" / "domain-profiles"
    domain_profiles = sorted(path.name for path in domain_root.glob("*.yaml"))
    if domain_profiles != ["economics.yaml"]:
        raise ValueError(f"economics package must include only economics domain profile, found {domain_profiles}")

    venue_profiles = sorted(path.stem for path in (skill_root / "venue-profiles").glob("*.yaml"))
    expected_venues = ["aer", "econometrica", "jpe", "qje", "restud"] if _has_pyyaml() else ["aer", "qje", "restud"]
    if venue_profiles != expected_venues:
        raise ValueError(f"economics package venue profiles mismatch: {venue_profiles}")

    manuscript = (skill_root / "skills" / "F_writing" / "manuscript-architect.md").read_text(encoding="utf-8")
    if "## Economics Overlay" not in manuscript:
        raise ValueError("economics manuscript-architect effective skill missing append overlay")

    stats = (skill_root / "skills" / "I_code" / "stats-engine.md").read_text(encoding="utf-8")
    for expected in ("The estimand, identifying variation", "Naive TWFE under staggered adoption"):
        if expected not in stats:
            raise ValueError("economics stats-engine effective skill missing replace_sections overlay")
    if not (skill_root / "skills" / "C_design" / "econ-identification-auditor.md").is_file():
        raise ValueError("economics package missing subject-specific skill")


def _assert_business_desktop_package(skill_root: Path) -> None:
    _assert_subject_marker(skill_root, "business")
    _assert_subject_manifest(skill_root, "business", "focused")
    registry_ids = _load_registry_ids(skill_root)
    for expected in ("business-journal-positioning-auditor", "stats-engine", "manuscript-architect"):
        if expected not in registry_ids:
            raise ValueError(f"business registry missing selected skill: {expected}")

    domain_profiles = sorted(path.name for path in (skill_root / "skills" / "domain-profiles").glob("*.yaml"))
    if domain_profiles != ["business-management.yaml"]:
        raise ValueError(f"business package domain profiles mismatch: {domain_profiles}")

    venue_profiles = sorted(path.stem for path in (skill_root / "venue-profiles").glob("*.yaml"))
    expected_venues = [
        "academy-of-management-journal",
        "journal-of-management",
        "journal-of-marketing",
        "organization-science",
        "strategic-management-journal",
    ]
    fallback_venues = [
        "academy-of-management-journal",
        "organization-science",
        "strategic-management-journal",
    ]
    if venue_profiles not in (expected_venues, fallback_venues):
        raise ValueError(f"business package venue profiles mismatch: {venue_profiles}")

    manuscript = (skill_root / "skills" / "F_writing" / "manuscript-architect.md").read_text(encoding="utf-8")
    if "## Business Overlay" not in manuscript:
        raise ValueError("business manuscript-architect missing append overlay")
    if not (skill_root / "skills" / "C_design" / "business-journal-positioning-auditor.md").is_file():
        raise ValueError("business package missing subject-specific skill")


def _assert_economics_accounting_desktop_package(skill_root: Path) -> None:
    _assert_subject_marker(skill_root, "economics-accounting")
    _assert_subject_manifest(
        skill_root,
        "economics-accounting",
        "focused",
        ["core", "economics", "accounting", "economics-accounting"],
    )
    registry_ids = _load_registry_ids(skill_root)
    for expected in ("econ-identification-auditor", "accounting-measurement-auditor",
                     "economics-accounting-bridge-auditor", "stats-engine"):
        if expected not in registry_ids:
            raise ValueError(f"economics-accounting registry missing selected skill: {expected}")
    for excluded in ("biomedical", "beamer-builder", "ai-fingerprint-scanner"):
        if excluded in registry_ids:
            raise ValueError(f"economics-accounting registry includes unselected skill: {excluded}")

    domain_profiles = sorted(path.name for path in (skill_root / "skills" / "domain-profiles").glob("*.yaml"))
    if domain_profiles != ["accounting.yaml", "economics.yaml"]:
        raise ValueError(f"economics-accounting package domain profiles mismatch: {domain_profiles}")

    venue_profiles = sorted(path.stem for path in (skill_root / "venue-profiles").glob("*.yaml"))
    expected_venues = [
        "accounting-review",
        "aer",
        "journal-of-accounting-research",
        "qje",
        "restud",
        "review-of-accounting-studies",
    ]
    if venue_profiles != expected_venues:
        raise ValueError(f"economics-accounting package venue profiles mismatch: {venue_profiles}")

    manuscript = (skill_root / "skills" / "F_writing" / "manuscript-architect.md").read_text(encoding="utf-8")
    _assert_file(skill_root / "skills/H_submission/economics-accounting-bridge-auditor.md",
                 "joint identification and measurement check")
    if "## Economics and Accounting Overlay" not in manuscript:
        raise ValueError("economics-accounting manuscript-architect missing composite overlay")

    stats = (skill_root / "skills" / "I_code" / "stats-engine.md").read_text(encoding="utf-8")
    if "archival accounting" not in stats:
        raise ValueError("economics-accounting stats-engine missing composite overlay")

    if not (skill_root / "skills" / "C_design" / "accounting-measurement-auditor.md").is_file():
        raise ValueError("economics-accounting package missing accounting subject-specific skill")


def _assert_finance_desktop_package(skill_root: Path) -> None:
    _assert_subject_marker(skill_root, "finance")
    _assert_subject_manifest(skill_root, "finance", "focused")
    registry_ids = _load_registry_ids(skill_root)
    for expected in ("finance-identification-risk-auditor", "stats-engine", "manuscript-architect"):
        if expected not in registry_ids:
            raise ValueError(f"finance registry missing selected skill: {expected}")

    domain_profiles = sorted(path.name for path in (skill_root / "skills" / "domain-profiles").glob("*.yaml"))
    if domain_profiles != ["finance.yaml"]:
        raise ValueError(f"finance package domain profiles mismatch: {domain_profiles}")

    venue_profiles = sorted(path.stem for path in (skill_root / "venue-profiles").glob("*.yaml"))
    expected_venues = [
        "financial-management",
        "journal-of-corporate-finance",
        "journal-of-finance",
        "journal-of-financial-economics",
        "review-of-financial-studies",
    ]
    fallback_venues = [
        "journal-of-finance",
        "journal-of-financial-economics",
        "review-of-financial-studies",
    ]
    if venue_profiles not in (expected_venues, fallback_venues):
        raise ValueError(f"finance package venue profiles mismatch: {venue_profiles}")

    stats = (skill_root / "skills" / "I_code" / "stats-engine.md").read_text(encoding="utf-8")
    for expected in ("asset pricing", "look-ahead bias"):
        if expected not in stats:
            raise ValueError("finance stats-engine effective skill missing replace_sections overlay")
    if not (skill_root / "skills" / "C_design" / "finance-identification-risk-auditor.md").is_file():
        raise ValueError("finance package missing subject-specific skill")


def _assert_command_invocation(
    plugin_root: Path,
    workflow_names: list[str],
    *,
    skill_name: str = SKILL_NAME,
) -> None:
    commands_dir = plugin_root / "commands"
    _assert_dir(commands_dir, "slash command directory")

    command_names = sorted(path.name for path in commands_dir.glob("*.md"))
    if command_names != workflow_names:
        missing = sorted(set(workflow_names) - set(command_names))
        extra = sorted(set(command_names) - set(workflow_names))
        raise ValueError(f"command/workflow mismatch; missing={missing}, extra={extra}")

    for command_name in command_names:
        command_path = commands_dir / command_name
        command_text = command_path.read_text(encoding="utf-8")
        expected_reference = f"skills/{SKILL_DIR_NAME}/workflows/{command_name}"
        if skill_name not in command_text or expected_reference not in command_text:
            raise ValueError(f"{command_path} must load {skill_name} and reference {expected_reference}")


def _assert_bundled_literature_mcp(
    plugin_root: Path,
    platform: str,
    *,
    mcp_server_name: str = MCP_SERVER_NAME,
) -> None:
    identity = _assert_lite_mcp_target_identity(plugin_root)
    binary_name = identity["binary"]
    assert isinstance(binary_name, str)
    provider_entrypoint = plugin_root / "bin" / binary_name
    _assert_file(provider_entrypoint, "bundled Rust Lite MCP entrypoint")
    if not provider_entrypoint.stat().st_mode & stat.S_IXUSR:
        raise ValueError(f"{provider_entrypoint} must be executable by the owner")

    if platform == "codex":
        codex_manifest_path = plugin_root / ".codex-plugin" / "plugin.json"
        codex_manifest = _read_json(codex_manifest_path)
        if codex_manifest.get("mcpServers") != "./.mcp.json":
            raise ValueError(f"{codex_manifest_path} mcpServers must point to ./.mcp.json")
        config_path = plugin_root / ".mcp.json"
        expected_command = f"./bin/{binary_name}"
    elif platform == "claude":
        config_path = plugin_root / ".claude-plugin" / "plugin.json"
        expected_command = f"${{CLAUDE_PLUGIN_ROOT}}/bin/{binary_name}"
    else:
        raise ValueError(f"unsupported bundled literature MCP platform: {platform}")
    expected_args = ["--transport", "stdio"]

    config_text = config_path.read_text(encoding="utf-8")
    for forbidden in (
        "QIONGLI_OPENALEX_EMAIL",
        "SEMANTIC_SCHOLAR_API_KEY",
        "qiongli mcp",
        "mcp/qiongli-literature-provider/index.mjs",
    ):
        if forbidden in config_text:
            raise ValueError(f"{config_path} must not contain forbidden bundled MCP config string: {forbidden}")

    config = _read_json(config_path)
    mcp_servers = config.get("mcpServers")
    if not isinstance(mcp_servers, dict):
        raise ValueError(f"{config_path} missing mcpServers")
    if mcp_server_name != MCP_SERVER_NAME and MCP_SERVER_NAME in mcp_servers:
        raise ValueError(f"{config_path} must not expose stable mcpServers.{MCP_SERVER_NAME}")
    server = mcp_servers.get(mcp_server_name)
    if not isinstance(server, dict):
        raise ValueError(f"{config_path} missing mcpServers.{mcp_server_name}")
    command = server.get("command")
    if command in FORBIDDEN_MARKETPLACE_MCP_COMMANDS or str(command).endswith((".sh", ".bat", ".cmd")):
        raise ValueError(f"{config_path} mcpServers.{mcp_server_name}.command must not use {command!r}")
    if command != expected_command:
        raise ValueError(
            f"{config_path} mcpServers.{mcp_server_name}.command expected "
            f"{expected_command}, found {command}"
        )
    if server.get("args") != expected_args:
        raise ValueError(
            f"{config_path} mcpServers.{mcp_server_name}.args expected {expected_args}, found {server.get('args')}"
        )


def _assert_lite_mcp_target_identity(plugin_root: Path) -> dict[str, object]:
    identity_path = plugin_root / "bin" / TARGET_IDENTITY_FILENAME
    _assert_file(identity_path, "Rust Lite MCP target identity")
    identity = _read_json(identity_path)
    required = {
        "schema_version",
        "component_version",
        "runtime_profile",
        "runtime_implementation",
        "target_policy",
        "target_triple",
        "platform",
        "architecture",
        "binary",
        "sha256",
        "size_bytes",
    }
    missing = sorted(required - set(identity))
    if missing:
        raise ValueError(f"{identity_path} missing required fields: {', '.join(missing)}")
    if identity["schema_version"] != "1.0":
        raise ValueError(f"{identity_path} schema_version must be 1.0")
    component_version = identity["component_version"]
    if not isinstance(component_version, str) or not component_version:
        raise ValueError(f"{identity_path} component_version must be a non-empty string")
    if identity["runtime_profile"] != "lite" or identity["runtime_implementation"] != "rust":
        raise ValueError(f"{identity_path} must describe the Rust Lite runtime")
    if identity["target_policy"] != "current-host-only":
        raise ValueError(f"{identity_path} target_policy must be current-host-only")

    target = identity["target_triple"]
    if not isinstance(target, str) or target not in LITE_MCP_TARGETS:
        raise ValueError(f"{identity_path} has unsupported target_triple: {target!r}")
    if identity["platform"] != target_platform(target):
        raise ValueError(f"{identity_path} platform does not match target_triple {target}")
    if identity["architecture"] != target_architecture(target):
        raise ValueError(f"{identity_path} architecture does not match target_triple {target}")

    binary_name = identity["binary"]
    if not isinstance(binary_name, str) or not binary_name or Path(binary_name).name != binary_name:
        raise ValueError(f"{identity_path} binary must be a filename")
    binary = identity_path.parent / binary_name
    _assert_file(binary, "target-identified Rust Lite MCP binary")
    expected_size = identity["size_bytes"]
    if not isinstance(expected_size, int) or expected_size != binary.stat().st_size:
        raise ValueError(f"{identity_path} size_bytes does not match {binary}")
    expected_digest = identity["sha256"]
    actual_digest = hashlib.sha256(binary.read_bytes()).hexdigest()
    if not isinstance(expected_digest, str) or expected_digest != actual_digest:
        raise ValueError(f"{identity_path} sha256 does not match {binary}")

    host_target = current_host_target(REPO_ROOT)
    if target != host_target:
        raise ValueError(
            f"{identity_path} target_triple={target} cannot be launched on validator host {host_target}"
        )
    return identity


def _substitute_plugin_mcp_value(value: object, plugin_root: Path) -> str:
    if not isinstance(value, str):
        raise ValueError(f"plugin MCP value must be a string, found {type(value).__name__}")
    replacements = {
        "${CLAUDE_PLUGIN_ROOT}": str(plugin_root),
        "${CLAUDE_PLUGIN_DATA}": str(plugin_root / ".data"),
        "${CLAUDE_PROJECT_DIR}": str(plugin_root),
    }
    rendered = value
    for needle, replacement in replacements.items():
        rendered = rendered.replace(needle, replacement)
    return rendered


def _plugin_mcp_config(plugin_root: Path, platform: str) -> dict[str, object]:
    if platform == "codex":
        manifest_path = plugin_root / ".codex-plugin" / "plugin.json"
        manifest = _read_json(manifest_path)
        mcp_servers = manifest.get("mcpServers")
        if isinstance(mcp_servers, str):
            config_path = plugin_root / mcp_servers
            return _read_json(config_path)
        if isinstance(mcp_servers, dict):
            return {"mcpServers": mcp_servers}
        raise ValueError(f"{manifest_path} missing plugin MCP server configuration")

    if platform == "claude":
        manifest_path = plugin_root / ".claude-plugin" / "plugin.json"
        manifest = _read_json(manifest_path)
        mcp_servers = manifest.get("mcpServers")
        if isinstance(mcp_servers, dict):
            return {"mcpServers": mcp_servers}
        config_path = plugin_root / ".mcp.json"
        if config_path.is_file():
            return _read_json(config_path)
        raise ValueError(f"{manifest_path} missing plugin MCP server configuration")

    raise ValueError(f"unsupported plugin MCP platform: {platform}")


def _plugin_mcp_server(plugin_root: Path, platform: str, mcp_server_name: str) -> dict[str, object]:
    config = _plugin_mcp_config(plugin_root, platform)
    mcp_servers = config.get("mcpServers")
    if not isinstance(mcp_servers, dict):
        raise ValueError(f"{plugin_root} plugin MCP config missing mcpServers")
    server = mcp_servers.get(mcp_server_name)
    if not isinstance(server, dict):
        raise ValueError(f"{plugin_root} plugin MCP config missing mcpServers.{mcp_server_name}")
    return server


def _plugin_mcp_cwd(plugin_root: Path, server: dict[str, object]) -> Path:
    raw_cwd = server.get("cwd", ".")
    cwd = _substitute_plugin_mcp_value(raw_cwd, plugin_root)
    path = Path(cwd)
    if not path.is_absolute():
        path = plugin_root / path
    return path.resolve()


def _load_lite_tool_smoke_fixture(path: Path) -> dict[str, object]:
    if not path.is_file():
        raise ValueError(
            f"missing Lite tool smoke fixture: {path}; "
            "release validation requires it unless --skip-lite-tool-smoke is explicit"
        )
    fixture = _read_json(path)
    if fixture.get("schema_version") != "1.0":
        raise ValueError(f"{path} schema_version must be 1.0")
    canary = fixture.get("canary_value")
    if not isinstance(canary, str) or not canary:
        raise ValueError(f"{path} canary_value must be a non-empty string")
    calls = fixture.get("calls")
    if not isinstance(calls, list) or not calls:
        raise ValueError(f"{path} calls must be a non-empty list")
    allowed_response_classes = {"success", "input_error", "bounded_local_result"}
    for index, call in enumerate(calls):
        label = f"{path} calls[{index}]"
        if not isinstance(call, dict):
            raise ValueError(f"{label} must be an object")
        if not isinstance(call.get("name"), str) or not call["name"]:
            raise ValueError(f"{label}.name must be a non-empty string")
        if not isinstance(call.get("arguments"), dict):
            raise ValueError(f"{label}.arguments must be an object")
        if call.get("expected_response_class") not in allowed_response_classes:
            raise ValueError(
                f"{label}.expected_response_class must be one of: "
                + ", ".join(sorted(allowed_response_classes))
            )
        side_effects = call.get("side_effects")
        if not isinstance(side_effects, dict):
            raise ValueError(f"{label}.side_effects must be an object")
        for field in ("config", "network", "loopback_listener"):
            if not isinstance(side_effects.get(field), bool):
                raise ValueError(f"{label}.side_effects.{field} must be a boolean")
        forbidden_output = call.get("forbidden_output")
        if not isinstance(forbidden_output, list) or not all(
            isinstance(item, str) and item for item in forbidden_output
        ):
            raise ValueError(f"{label}.forbidden_output must be a list of non-empty strings")
        equalities = call.get("required_output_equalities", [])
        if not isinstance(equalities, list):
            raise ValueError(f"{label}.required_output_equalities must be a list")
        for equality_index, equality in enumerate(equalities):
            equality_label = f"{label}.required_output_equalities[{equality_index}]"
            if not isinstance(equality, dict) or set(equality) != {"left", "right"}:
                raise ValueError(f"{equality_label} must contain only left and right")
            if not all(
                isinstance(equality[field], str) and equality[field].startswith("/")
                for field in ("left", "right")
            ):
                raise ValueError(f"{equality_label} values must be JSON pointers")
    return fixture


def _lite_tool_smoke_requests(
    fixture: dict[str, object],
    *,
    first_id: int = 100,
) -> tuple[list[dict[str, object]], dict[int, dict[str, object]]]:
    raw_calls = fixture["calls"]
    assert isinstance(raw_calls, list)
    requests: list[dict[str, object]] = []
    calls_by_id: dict[int, dict[str, object]] = {}
    for offset, raw_call in enumerate(raw_calls):
        assert isinstance(raw_call, dict)
        request_id = first_id + offset
        call = dict(raw_call)
        calls_by_id[request_id] = call
        requests.append(
            {
                "jsonrpc": "2.0",
                "id": request_id,
                "method": "tools/call",
                "params": {
                    "name": call["name"],
                    "arguments": call["arguments"],
                },
            }
        )
    return requests, calls_by_id


def _assert_lite_tool_smoke_responses(
    *,
    fixture_path: Path,
    fixture: dict[str, object],
    calls_by_id: dict[int, dict[str, object]],
    response_by_id: dict[object, dict[str, object]],
    tool_names: set[str],
    stdout: str,
    stderr: str,
) -> None:
    combined_output = f"{stdout}\n{stderr}"
    canary = fixture["canary_value"]
    assert isinstance(canary, str)
    forbidden_values = {canary}
    for call in calls_by_id.values():
        raw_forbidden = call["forbidden_output"]
        assert isinstance(raw_forbidden, list)
        forbidden_values.update(
            str(item).replace("${canary_value}", canary)
            for item in raw_forbidden
        )
    leaked = sorted(value for value in forbidden_values if value and value in combined_output)
    if leaked:
        raise ValueError(
            f"{fixture_path} forbidden output appeared in Lite MCP response: "
            + ", ".join(repr(item) for item in leaked)
        )

    for request_id, call in calls_by_id.items():
        name = call["name"]
        assert isinstance(name, str)
        if name not in tool_names:
            raise ValueError(f"{fixture_path} smoke tool is absent from tools/list: {name}")
        response = response_by_id.get(request_id)
        if not isinstance(response, dict):
            raise ValueError(f"{fixture_path} smoke tool returned no response: {name}")
        error = response.get("error")
        if isinstance(error, dict) and error.get("code") == -32601:
            raise ValueError(f"{fixture_path} smoke tool is listed but not dispatched: {name}")

        expected_class = call["expected_response_class"]
        if expected_class == "input_error":
            input_error = isinstance(error, dict) and error.get("code") == -32602
            result = response.get("result")
            tool_error = isinstance(result, dict) and result.get("isError") is True
            if not input_error and not tool_error:
                raise ValueError(
                    f"{fixture_path} smoke tool {name} expected input_error, found {response}"
                )
            continue

        if error is not None:
            raise ValueError(
                f"{fixture_path} smoke tool {name} expected {expected_class}, found error {error}"
            )
        result = response.get("result")
        if not isinstance(result, dict) or result.get("isError") is True:
            raise ValueError(
                f"{fixture_path} smoke tool {name} expected {expected_class}, found {response}"
            )
        if not isinstance(result.get("content"), list):
            raise ValueError(
                f"{fixture_path} smoke tool {name} expected {expected_class} "
                "with result.content list"
            )
        if not isinstance(result.get("structuredContent"), dict):
            raise ValueError(
                f"{fixture_path} smoke tool {name} expected {expected_class} "
                "with result.structuredContent object"
            )
        structured = result["structuredContent"]
        for equality in call.get("required_output_equalities", []):
            try:
                left = _resolve_json_pointer(structured, equality["left"])
                right = _resolve_json_pointer(structured, equality["right"])
            except (IndexError, KeyError, TypeError, ValueError) as exc:
                raise ValueError(
                    f"{fixture_path} smoke tool {name} could not resolve compatibility "
                    f"assertion {equality}: {exc}"
                ) from exc
            if left != right:
                raise ValueError(
                    f"{fixture_path} smoke tool {name} compatibility assertion failed: "
                    f"{equality['left']} != {equality['right']}"
                )


def _resolve_json_pointer(value: object, pointer: str) -> object:
    current = value
    for raw_token in pointer.removeprefix("/").split("/"):
        token = raw_token.replace("~1", "/").replace("~0", "~")
        if isinstance(current, list):
            current = current[int(token)]
        elif isinstance(current, dict):
            current = current[token]
        else:
            raise TypeError(f"{pointer} traverses a non-container value")
    return current


def _assert_plugin_mcp_server_launches(
    plugin_root: Path,
    platform: str,
    *,
    mcp_server_name: str = MCP_SERVER_NAME,
    safety_fixture: Path = DEFAULT_LITE_TOOL_SMOKE_FIXTURE,
    run_tool_smoke: bool = True,
) -> set[str]:
    server = _plugin_mcp_server(plugin_root, platform, mcp_server_name)
    command = _substitute_plugin_mcp_value(server.get("command"), plugin_root)
    args_value = server.get("args", [])
    if not isinstance(args_value, list):
        raise ValueError(f"{plugin_root} mcpServers.{mcp_server_name}.args must be a list")
    args = [_substitute_plugin_mcp_value(item, plugin_root) for item in args_value]
    cwd = _plugin_mcp_cwd(plugin_root, server)
    if not cwd.is_dir():
        raise ValueError(f"{plugin_root} mcpServers.{mcp_server_name}.cwd does not exist: {cwd}")

    requests: list[dict[str, object]] = [
        {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": "2025-06-18",
                "capabilities": {},
                "clientInfo": {"name": "qiongli-marketplace-validator", "version": "0.0.0"},
            },
        },
        {"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}},
    ]
    fixture: dict[str, object] | None = None
    calls_by_id: dict[int, dict[str, object]] = {}
    if run_tool_smoke:
        fixture = _load_lite_tool_smoke_fixture(safety_fixture)
        smoke_requests, calls_by_id = _lite_tool_smoke_requests(fixture)
        requests.extend(smoke_requests)
    request_payload = "\n".join(
        [*(json.dumps(item, separators=(",", ":")) for item in requests), ""]
    )

    runtime_env = os.environ.copy()
    runtime_env["QIONGLI_ZOTERO_LOCAL_ENABLED"] = "false"

    with tempfile.TemporaryDirectory(prefix="qiongli-lite-tool-smoke-config-") as config_home:
        runtime_env["QIONGLI_CONFIG_HOME"] = config_home
        try:
            result = subprocess.run(
                [command, *args],
                cwd=cwd,
                env=runtime_env,
                input=request_payload,
                text=True,
                capture_output=True,
                timeout=20,
                check=False,
            )
        except FileNotFoundError as exc:
            raise ValueError(
                f"{plugin_root} mcpServers.{mcp_server_name} command could not be launched: {command}"
            ) from exc
        except subprocess.TimeoutExpired as exc:
            raise ValueError(f"{plugin_root} mcpServers.{mcp_server_name} did not answer tools/list") from exc

    if result.returncode != 0:
        stderr = result.stderr.strip()
        raise ValueError(
            f"{plugin_root} mcpServers.{mcp_server_name} exited with {result.returncode}: {stderr}"
        )

    responses: list[dict[str, object]] = []
    for line in result.stdout.splitlines():
        if not line.strip():
            continue
        try:
            item = json.loads(line)
        except json.JSONDecodeError as exc:
            raise ValueError(f"{plugin_root} mcpServers.{mcp_server_name} emitted invalid JSON: {line}") from exc
        if isinstance(item, dict):
            responses.append(item)

    response_by_id = {item.get("id"): item for item in responses}
    initialize = response_by_id.get(1)
    tools_list = response_by_id.get(2)
    if not isinstance(initialize, dict) or "result" not in initialize:
        raise ValueError(f"{plugin_root} mcpServers.{mcp_server_name} did not initialize successfully")
    if not isinstance(tools_list, dict):
        raise ValueError(f"{plugin_root} mcpServers.{mcp_server_name} did not return tools/list")
    result_payload = tools_list.get("result")
    if not isinstance(result_payload, dict):
        raise ValueError(f"{plugin_root} mcpServers.{mcp_server_name} tools/list missing result")
    tools = result_payload.get("tools")
    if not isinstance(tools, list):
        raise ValueError(f"{plugin_root} mcpServers.{mcp_server_name} tools/list missing tools")

    tool_names = {tool.get("name") for tool in tools if isinstance(tool, dict) and isinstance(tool.get("name"), str)}
    missing_tools = sorted(MCP_LAUNCH_REQUIRED_TOOLS - tool_names)
    if missing_tools:
        raise ValueError(
            f"{plugin_root} mcpServers.{mcp_server_name} tools/list missing required tools: "
            + ", ".join(missing_tools)
        )
    if run_tool_smoke:
        assert fixture is not None
        _assert_lite_tool_smoke_responses(
            fixture_path=safety_fixture,
            fixture=fixture,
            calls_by_id=calls_by_id,
            response_by_id=response_by_id,
            tool_names=tool_names,
            stdout=result.stdout,
            stderr=result.stderr,
        )
    return tool_names


def _assert_manifest(
    platform: str,
    manifest_path: Path,
    expected_version: str,
    *,
    expected_plugin_name: str = PLUGIN_NAME,
    expected_skill_name: str = SKILL_NAME,
) -> None:
    manifest = _read_json(manifest_path)
    for key in ("name", "version", "description"):
        if not manifest.get(key):
            raise ValueError(f"{manifest_path} missing required field: {key}")
    if manifest["name"] != expected_plugin_name:
        raise ValueError(f"{manifest_path} expected name {expected_plugin_name}, found {manifest['name']}")
    if manifest["version"] != expected_version:
        raise ValueError(f"{manifest_path} expected version {expected_version}, found {manifest['version']}")

    if platform == "codex":
        if "commands" in manifest:
            raise ValueError(f"{manifest_path} must not declare Codex commands in plugin.json")
        if manifest.get("skills") != "./skills/":
            raise ValueError(f"{manifest_path} must expose skills via ./skills/")
        interface = manifest.get("interface")
        if not isinstance(interface, dict):
            raise ValueError(f"{manifest_path} missing Codex interface metadata")
        prompts = interface.get("defaultPrompt")
        if not isinstance(prompts, list) or not any(f"${expected_skill_name}" in str(item) for item in prompts):
            raise ValueError(f"{manifest_path} defaultPrompt must include ${expected_skill_name}")
    elif platform == "claude":
        if manifest.get("skills") != "./skills/":
            raise ValueError(f"{manifest_path} must expose Claude skills via ./skills/")
        if manifest.get("commands") != "./commands/":
            raise ValueError(f"{manifest_path} must expose Claude commands via ./commands/")


def _platform_for_target(target: PlatformTarget) -> str:
    platform = plugin_manifest_platform(target)
    if platform in {"codex", "claude"}:
        return platform
    raise ValueError(
        f"platform target {target.target_id} adapter.plugin_manifest_platform={platform!r} "
        "does not map to a plugin manifest platform"
    )


def _target_by_recommended_key(targets: dict[str, PlatformTarget], recommended_key: str) -> PlatformTarget:
    matches = sorted(
        (
            target
            for target in targets.values()
            if target.release_download.get("recommended_key") == recommended_key
        ),
        key=lambda target: target.target_id,
    )
    if len(matches) != 1:
        raise ValueError(
            "platform target registry must define exactly one "
            f"release_download.recommended_key={recommended_key!r}; found {len(matches)}"
        )
    return matches[0]


def _assert_target_paths(root: Path, target: PlatformTarget, artifact: Path) -> None:
    missing = missing_required_paths(root, target)
    if missing:
        raise ValueError(
            f"{artifact} target {target.target_id} missing required paths: " + ", ".join(missing)
        )
    forbidden = present_forbidden_paths(root, target)
    if forbidden:
        raise ValueError(
            f"{artifact} target {target.target_id} contains forbidden paths: " + ", ".join(forbidden)
        )


def _validate_artifact(
    artifact: Path,
    spec: PlatformTarget,
    expected_repo_tag: str,
    expected_version: str,
    *,
    plugin_name: str = PLUGIN_NAME,
    subject: str | None = None,
    coverage: str | None = None,
    skill_name: str = SKILL_NAME,
    subject_label: str | None = None,
    safety_fixture: Path = DEFAULT_LITE_TOOL_SMOKE_FIXTURE,
    run_tool_smoke: bool = True,
) -> str:
    platform = _platform_for_target(spec)
    with tempfile.TemporaryDirectory(prefix=f"qiongli-{platform}-artifact-") as tmp:
        bundle_root = _extract_marketplace_root(artifact, Path(tmp))
        plugin_root = (bundle_root / "plugins" / plugin_name).resolve()
        _assert_target_paths(plugin_root, spec, artifact)
        manifest_path = plugin_root / (".codex-plugin" if platform == "codex" else ".claude-plugin") / "plugin.json"
        skill_root = plugin_root / "skills" / SKILL_DIR_NAME

        _assert_root_plugin_manifest(plugin_root, plugin_name)
        _assert_manifest(
            platform,
            manifest_path,
            expected_version,
            expected_plugin_name=plugin_name,
            expected_skill_name=skill_name,
        )
        workflow_names = _assert_skill_invocation(skill_root, expected_repo_tag, skill_name=skill_name)
        if subject is not None:
            _assert_subject_marker(skill_root, subject)
            _assert_subject_manifest(skill_root, subject, coverage or "complete")
        if spec.command_surface == "slash-commands":
            _assert_command_invocation(plugin_root, workflow_names, skill_name=skill_name)
        if spec.bundled_mcp_mode != "none":
            _assert_bundled_literature_mcp(
                plugin_root,
                platform,
                mcp_server_name=_mcp_server_name_for_plugin(plugin_name),
            )
            _assert_plugin_mcp_server_launches(
                plugin_root,
                platform,
                mcp_server_name=_mcp_server_name_for_plugin(plugin_name),
                safety_fixture=safety_fixture,
                run_tool_smoke=run_tool_smoke,
            )

    label = subject_label or subject
    subject_suffix = f" ({label})" if label else ""
    checked = f"{skill_name} invocation checked"
    if spec.bundled_mcp_mode != "none":
        checked += "; bundled literature MCP checked; MCP startup checked"
    archive_label = " ZIP" if artifact.suffix == ".zip" else ""
    return f"[OK] {platform} marketplace{archive_label} artifact{subject_suffix}: {checked} [target_id={spec.target_id}]"


def _validate_claude_desktop_artifact(
    artifact: Path,
    expected_repo_tag: str,
    subject: str,
    *,
    skill_name: str = SKILL_NAME,
    subject_label: str | None = None,
    target: PlatformTarget | None = None,
) -> str:
    file_count = _assert_claude_desktop_zip_budget(artifact, subject, skill_name=skill_name)
    with tempfile.TemporaryDirectory(prefix=f"qiongli-claude-desktop-{subject}-artifact-") as tmp:
        skill_root = _extract_single_zip_root(artifact, Path(tmp))
        if skill_root.name != skill_name:
            raise ValueError(f"{artifact} must contain top-level {skill_name}/ directory")
        if target is not None:
            _assert_target_paths(skill_root, target, artifact)
        _assert_skill_invocation(skill_root, expected_repo_tag, skill_name=skill_name)
        if subject == "economics":
            _assert_economics_desktop_package(skill_root)
        elif subject == "business":
            _assert_business_desktop_package(skill_root)
        elif subject == "economics-accounting":
            _assert_economics_accounting_desktop_package(skill_root)
        elif subject == "finance":
            _assert_finance_desktop_package(skill_root)
        elif subject == "core":
            _assert_core_desktop_package(skill_root)
        else:
            _assert_focused_desktop_package(skill_root, subject)
        _assert_file(skill_root / "skills-core.md", "consolidated skill core")
        _assert_file(skill_root / "skills-summary.md", "consolidated skill summary")
        if (skill_root / ".claude-plugin").exists():
            raise ValueError(f"{artifact} must not include Claude Code plugin metadata")
        if (skill_root / "commands").exists():
            raise ValueError(f"{artifact} must not include Claude Code slash command wrappers")

    label = subject_label or subject
    target_suffix = f" [target_id={target.target_id}]" if target is not None else ""
    return (
        f"[OK] claude-desktop skill artifact ({label}): {skill_name} invocation checked; "
        f"{file_count}/{CLAUDE_DESKTOP_FILE_BUDGET} files under desktop file budget{target_suffix}"
    )


def _validate_direct_desktop_plugin_artifact(
    artifact: Path,
    expected_repo_tag: str,
    expected_version: str,
    target: PlatformTarget,
    *,
    plugin_name: str = PLUGIN_NAME,
    skill_name: str = SKILL_NAME,
    subject_label: str | None = None,
    safety_fixture: Path = DEFAULT_LITE_TOOL_SMOKE_FIXTURE,
    run_tool_smoke: bool = True,
) -> str:
    with tempfile.TemporaryDirectory(prefix="qiongli-direct-desktop-plugin-") as tmp:
        plugin_root = _extract_single_zip_root(artifact, Path(tmp))
        if plugin_root.name != plugin_name:
            raise ValueError(f"{artifact} must contain top-level {plugin_name}/ directory")

        _assert_target_paths(plugin_root, target, artifact)
        _assert_root_plugin_manifest(plugin_root, plugin_name)
        _assert_manifest(
            "claude",
            plugin_root / ".claude-plugin" / "plugin.json",
            expected_version,
            expected_plugin_name=plugin_name,
            expected_skill_name=skill_name,
        )
        if (plugin_root / ".codex-plugin").exists():
            raise ValueError(f"{artifact} must not include Codex plugin metadata")
        if (plugin_root / ".mcp.json").exists():
            raise ValueError(f"{artifact} must not include Codex MCP config")

        skills_root = plugin_root / "skills"
        _assert_dir(skills_root, "plugin skills directory")
        skill_root = skills_root / SKILL_DIR_NAME
        extra_skill_dirs = sorted(
            path.name
            for path in skills_root.iterdir()
            if path.is_dir() and path.name != SKILL_DIR_NAME
        )
        if extra_skill_dirs:
            raise ValueError(
                f"{artifact} must not include Codex workflow wrapper skills: "
                + ", ".join(extra_skill_dirs[:5])
            )
        workflow_names = _assert_skill_invocation(skill_root, expected_repo_tag, skill_name=skill_name)
        _assert_subject_marker(skill_root, "core")
        _assert_subject_manifest(skill_root, "core", "complete")
        _assert_command_invocation(plugin_root, workflow_names, skill_name=skill_name)
        _assert_bundled_literature_mcp(
            plugin_root,
            "claude",
            mcp_server_name=_mcp_server_name_for_plugin(plugin_name),
        )
        _assert_plugin_mcp_server_launches(
            plugin_root,
            "claude",
            mcp_server_name=_mcp_server_name_for_plugin(plugin_name),
            safety_fixture=safety_fixture,
            run_tool_smoke=run_tool_smoke,
        )

    subject_suffix = f" ({subject_label})" if subject_label else ""
    return (
        f"[OK] claude-desktop direct plugin artifact{subject_suffix}: "
        f"{skill_name} invocation checked; bundled literature MCP checked; "
        f"MCP startup checked [target_id={target.target_id}]"
    )


def _validate_subject_specialization(root: Path) -> None:
    try:
        try:
            from scripts.audit_subject_specialization import audit_subject_specialization
        except ModuleNotFoundError as exc:
            if exc.name == "yaml":
                raise
            from audit_subject_specialization import audit_subject_specialization
    except ModuleNotFoundError as exc:
        if exc.name != "yaml":
            raise
        warnings.warn(
            "Skipping subject specialization audit because optional dependency PyYAML is unavailable.",
            RuntimeWarning,
            stacklevel=2,
        )
        return

    findings = audit_subject_specialization(root)
    if not findings:
        return
    details = "\n".join(f"{finding.subject}: {finding.code}: {finding.message}" for finding in findings)
    raise ValueError(f"Subject specialization audit failed:\n{details}")


def _validate_subject_eval_cases(root: Path) -> None:
    try:
        try:
            from scripts.audit_subject_eval_cases import audit_subject_eval_cases
        except ModuleNotFoundError as exc:
            if exc.name == "yaml":
                raise
            from audit_subject_eval_cases import audit_subject_eval_cases
    except ModuleNotFoundError as exc:
        if exc.name != "yaml":
            raise
        warnings.warn(
            "Skipping subject eval case audit because optional dependency PyYAML is unavailable.",
            RuntimeWarning,
            stacklevel=2,
        )
        return

    findings = audit_subject_eval_cases(root)
    if not findings:
        return
    details = "\n".join(f"{finding.case_id}: {finding.code}: {finding.message}" for finding in findings)
    raise ValueError(f"Subject eval case audit failed:\n{details}")


def validate(
    root: Path,
    dist_dir: Path,
    *,
    run_tool_smoke: bool = True,
) -> list[str]:
    root = root.resolve()
    dist_dir = dist_dir.resolve()
    expected_repo_tag = (RepoLayout(root).workflow / "VERSION").read_text(encoding="utf-8").strip()
    expected_version = expected_repo_tag.removeprefix("v")
    targets = load_platform_targets(root)
    marketplace_specs = {
        "codex": _target_by_recommended_key(targets, "codex"),
        "claude": _target_by_recommended_key(targets, "claude_code"),
    }
    direct_desktop_target = _target_by_recommended_key(targets, "claude_desktop_plugin")
    desktop_skill_target = _target_by_recommended_key(targets, "claude_desktop_skill")
    safety_fixture = root / LITE_TOOL_SMOKE_FIXTURE_RELATIVE
    if run_tool_smoke:
        _load_lite_tool_smoke_fixture(safety_fixture)

    artifacts = build_artifacts(root, expected_repo_tag, dist_dir)
    by_platform = {artifact.name: artifact for artifact in artifacts}
    messages: list[str] = []

    if _is_prerelease_tag(expected_repo_tag):
        for platform in ("codex", "claude"):
            spec = marketplace_specs[platform]
            artifact_name = f"{NEXT_PLUGIN_NAME}-{platform}-plugin-{expected_repo_tag}.tar.gz"
            artifact = by_platform.get(artifact_name)
            if artifact is None:
                raise ValueError(f"expected {platform} next marketplace artifact: {artifact_name}")
            messages.append(
                _validate_artifact(
                    artifact,
                    spec,
                    expected_repo_tag,
                    expected_version,
                    plugin_name=NEXT_PLUGIN_NAME,
                    subject="core",
                    coverage="complete",
                    skill_name=NEXT_SKILL_NAME,
                    subject_label="core-next",
                    safety_fixture=safety_fixture,
                    run_tool_smoke=run_tool_smoke,
                )
            )
            if platform == "claude":
                zip_name = f"{NEXT_PLUGIN_NAME}-claude-plugin-{expected_repo_tag}.zip"
                zip_artifact = by_platform.get(zip_name)
                if zip_artifact is None:
                    raise ValueError(f"expected claude next marketplace ZIP artifact: {zip_name}")
                messages.append(
                    _validate_artifact(
                        zip_artifact,
                        spec,
                        expected_repo_tag,
                        expected_version,
                        plugin_name=NEXT_PLUGIN_NAME,
                        subject="core",
                        coverage="complete",
                        skill_name=NEXT_SKILL_NAME,
                        subject_label="core-next",
                        safety_fixture=safety_fixture,
                        run_tool_smoke=run_tool_smoke,
                    )
                )

        desktop_name = f"{NEXT_PLUGIN_NAME}-claude-desktop-skill-core-{expected_repo_tag}.zip"
        desktop_artifact = by_platform.get(desktop_name)
        if desktop_artifact is None:
            raise ValueError(f"expected claude-desktop next core artifact: {desktop_name}")
        messages.append(
            _validate_claude_desktop_artifact(
                desktop_artifact,
                expected_repo_tag,
                "core",
                skill_name=NEXT_SKILL_NAME,
                subject_label="core-next",
                target=desktop_skill_target,
            )
        )
        direct_plugin_name = f"{NEXT_PLUGIN_NAME}-claude-desktop-plugin-{expected_repo_tag}.zip"
        direct_plugin_artifact = by_platform.get(direct_plugin_name)
        if direct_plugin_artifact is None:
            raise ValueError(f"expected claude-desktop next direct plugin artifact: {direct_plugin_name}")
        messages.append(
            _validate_direct_desktop_plugin_artifact(
                direct_plugin_artifact,
                expected_repo_tag,
                expected_version,
                direct_desktop_target,
                plugin_name=NEXT_PLUGIN_NAME,
                skill_name=NEXT_SKILL_NAME,
                subject_label="core-next",
                safety_fixture=safety_fixture,
                run_tool_smoke=run_tool_smoke,
            )
        )

        _validate_subject_specialization(root)
        _validate_subject_eval_cases(root)
        return messages

    for platform, spec in marketplace_specs.items():
        artifact_name = f"{PLUGIN_NAME}-{platform}-plugin-{expected_repo_tag}.tar.gz"
        artifact = by_platform.get(artifact_name)
        if artifact is None:
            raise ValueError(f"expected {platform} artifact: {artifact_name}")
        messages.append(
            _validate_artifact(
                artifact,
                spec,
                expected_repo_tag,
                expected_version,
                safety_fixture=safety_fixture,
                run_tool_smoke=run_tool_smoke,
            )
        )
        if platform == "claude":
            zip_name = f"{PLUGIN_NAME}-claude-plugin-{expected_repo_tag}.zip"
            zip_artifact = by_platform.get(zip_name)
            if zip_artifact is None:
                raise ValueError(f"expected claude ZIP artifact: {zip_name}")
            messages.append(
                _validate_artifact(
                    zip_artifact,
                    spec,
                    expected_repo_tag,
                    expected_version,
                    safety_fixture=safety_fixture,
                    run_tool_smoke=run_tool_smoke,
                )
            )

    direct_plugin_name = f"{PLUGIN_NAME}-claude-desktop-plugin-{expected_repo_tag}.zip"
    direct_plugin_artifact = by_platform.get(direct_plugin_name)
    if direct_plugin_artifact is None:
        raise ValueError(f"expected claude-desktop direct plugin artifact: {direct_plugin_name}")
    messages.append(
        _validate_direct_desktop_plugin_artifact(
            direct_plugin_artifact,
            expected_repo_tag,
            expected_version,
            direct_desktop_target,
            safety_fixture=safety_fixture,
            run_tool_smoke=run_tool_smoke,
        )
    )

    for subject in _marketplace_subjects(root):
        plugin_name = f"{PLUGIN_NAME}-{subject}"
        for platform in ("codex", "claude"):
            spec = marketplace_specs[platform]
            artifact_name = f"{plugin_name}-{platform}-plugin-{expected_repo_tag}.tar.gz"
            artifact = by_platform.get(artifact_name)
            if artifact is None:
                raise ValueError(f"expected {platform} marketplace {subject} artifact: {artifact_name}")
            messages.append(
                _validate_artifact(
                    artifact,
                    spec,
                    expected_repo_tag,
                    expected_version,
                    plugin_name=plugin_name,
                    subject=subject,
                    coverage="complete",
                    safety_fixture=safety_fixture,
                    run_tool_smoke=run_tool_smoke,
                )
            )
            if platform == "claude":
                zip_name = f"{plugin_name}-claude-plugin-{expected_repo_tag}.zip"
                zip_artifact = by_platform.get(zip_name)
                if zip_artifact is None:
                    raise ValueError(f"expected claude marketplace {subject} ZIP artifact: {zip_name}")
                messages.append(
                    _validate_artifact(
                        zip_artifact,
                        spec,
                        expected_repo_tag,
                        expected_version,
                        plugin_name=plugin_name,
                        subject=subject,
                        coverage="complete",
                        safety_fixture=safety_fixture,
                        run_tool_smoke=run_tool_smoke,
                    )
                )

    for subject in _desktop_subjects(root):
        desktop_name = f"{PLUGIN_NAME}-claude-desktop-skill-{subject}-{expected_repo_tag}.zip"
        desktop_artifact = by_platform.get(desktop_name)
        if desktop_artifact is None:
            raise ValueError(f"expected claude-desktop {subject} artifact: {desktop_name}")
        messages.append(
            _validate_claude_desktop_artifact(
                desktop_artifact,
                expected_repo_tag,
                subject,
                target=desktop_skill_target,
            )
        )

    legacy_desktop_name = f"{PLUGIN_NAME}-claude-desktop-skill-{expected_repo_tag}.zip"
    legacy_desktop_artifact = by_platform.get(legacy_desktop_name)
    if legacy_desktop_artifact is None:
        raise ValueError(f"expected legacy claude-desktop artifact: {legacy_desktop_name}")
    messages.append(
        _validate_claude_desktop_artifact(
            legacy_desktop_artifact,
            expected_repo_tag,
            "core",
            target=desktop_skill_target,
        )
    )

    _validate_subject_specialization(root)
    _validate_subject_eval_cases(root)

    return messages


def _client_activation_target_ids(targets: dict[str, PlatformTarget]) -> list[str]:
    return sorted(
        target_id
        for target_id, target in targets.items()
        if target.smoke.get("client_activation_check") == "local_install_acceptance"
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate marketplace artifacts install Qiongli and expose platform invocation surfaces."
    )
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--dist-dir", type=Path, help="Directory for temporary artifact builds. Defaults to a temp dir.")
    parser.add_argument(
        "--skip-lite-tool-smoke",
        action="store_true",
        help=(
            "Compatibility-only escape hatch: validate startup and tools/list without "
            "executing content/mcp-contracts/fixtures/lite-tool-smoke-calls.json."
        ),
    )
    args = parser.parse_args(argv)

    try:
        if args.dist_dir is None:
            with tempfile.TemporaryDirectory(prefix="qiongli-marketplace-validate-") as tmp:
                messages = validate(
                    args.root,
                    Path(tmp),
                    run_tool_smoke=not args.skip_lite_tool_smoke,
                )
        else:
            messages = validate(
                args.root,
                args.dist_dir,
                run_tool_smoke=not args.skip_lite_tool_smoke,
            )
    except ValueError as exc:
        print(f"[FAIL] marketplace validation: {exc}")
        return 1

    for message in messages:
        print(message)
    if args.skip_lite_tool_smoke:
        print("[SKIP] Lite tool smoke calls skipped by explicit compatibility flag")
    else:
        print(f"[OK] Lite tool smoke calls checked from {LITE_TOOL_SMOKE_FIXTURE_RELATIVE}")
    print("[OK] structural archive checks completed")
    target_ids = _client_activation_target_ids(load_platform_targets(args.root))
    target_list = ", ".join(target_ids) if target_ids else "none"
    print(
        "[SKIP] client CLI activation checks skipped for targets: "
        f"{target_list}; run scripts/release_local_install_check.py"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
