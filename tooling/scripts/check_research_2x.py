"""Local and PR gate for the native research content and contracts."""
from __future__ import annotations

import argparse
import hashlib
import os
from pathlib import Path
import subprocess
import sys
import tempfile

from scripts.audit_skill_sections import audit_skills

ROOT = Path(__file__).resolve().parents[2]
CONTRACT_SHA = "b77b901b552bb235edde21476763cab6149b63d329d124cf00c92c2fece6cf63"
MODULES = (
    "boundary_interviewer_contract", "method_diagnostics", "paper_reading_summary_contract",
    "pilot905_host_capability_matrix", "data_lifecycle_policy",
    "research_standard_validator", "team_run_acceptance", "worker_orchestration_contract",
    "distribution_materialization_docs", "sync_versions", "isolated_fixtures",
    "workflow_contract_doc", "skill_contract_alignment", "literature_contract",
    "academic_idea_funnel_contract", "native_marketplace_plugins",
    "native_cli_release", "native_release_assets", "native_registry_packages", "release_automation",
)
# The separate compatibility suite owns Python runtime and Lite packaging.
LEGACY = {
    "1.x generated plugin and distribution trees": (
        "command_workflow_alignment", "cross_platform_routing_grill_contract", "distribution_payloads",
        "materialize_distribution_payloads", "plugin_artifacts", "plugin_distribution_contract",
        "plugin_manifests", "qiongli_naming", "npm_package_contract", "claude_desktop_skill_artifact",
    ),
    "1.x Lite binary and Python compatibility": (
        "mcp_stdio_server", "lite_full_mcp_parity", "lite_mcp_contract", "lite_mcp_behavior_contract",
        "lite_mcp_binary_artifacts", "capability_contract_v2", "capability_contract_v2_smoke",
        "literature_mcpb_artifact", "install_qiongli", "universal_installer",
    ),
}


def run_gate(base: str, home: Path) -> None:
    env = dict(os.environ, HOME=str(home), USERPROFILE=str(home),
               QIONGLI_CONFIG_HOME=str(home / "config"), PYTHONDONTWRITEBYTECODE="1",
               PYTHONPATH=str(ROOT))
    env.pop("QIONGLI", None)
    for name, folder in (("CARGO_HOME", ".cargo"), ("RUSTUP_HOME", ".rustup")):
        env.setdefault(name, str(Path.home() / folder))
    env.setdefault("CARGO_TARGET_DIR", str(ROOT / "packages/qiongli-native/target"))

    def run(*args: str) -> None:
        print("+", *args, flush=True)
        subprocess.run(args, cwd=ROOT, env=env, check=True)

    py = sys.executable
    run(py, "scripts/validate_research_standard.py", "--strict")
    audit = audit_skills(ROOT)
    print(f"Complete skills: {audit.complete_skills}/{audit.total_skills}", flush=True)
    print(f"Compatibility names: {audit.alias_count}", flush=True)
    if (audit.total_skills, audit.alias_count) != (20, 62) or audit.has_gaps:
        raise SystemExit("Expected 20 complete scenarios and 62 compatibility names")
    for guard in ("generated_payload_edits", "frozen_migration_baseline", "frozen_2x_architecture_baseline"):
        run(py, f"scripts/check_{guard}.py", "--base-ref", base)
    contract = ROOT / "content/standards/research-workflow-contract.yaml"
    if hashlib.sha256(contract.read_bytes()).hexdigest() != CONTRACT_SHA:
        raise SystemExit(f"Pinned workflow contract changed: {contract}")
    run(py, "scripts/sync_versions.py", "--check")
    run(py, "-m", "unittest", "tests.test_task_routes", "tests.test_validate_project_artifacts",
        "tests.test_coursework_dissertation_contract", "tests.test_audit_skill_sections")
    run(py, "evals/runner/run_suite.py")
    run(py, "tooling/scripts/update_program_roadmap.py", "--check")
    run(py, "scripts/validate_capability_contract.py", "--require-complete")
    run(py, "-m", "unittest", "tests.test_mcp_contract_fixtures", "tests.test_orchestrator_workflows")
    run("cargo", "build", "--manifest-path", "packages/qiongli-native/Cargo.toml", "-p", "qiongli", "--locked")
    for reason, names in LEGACY.items():
        print("Separate checks for", reason, ", ".join(names), flush=True)
    run(py, "-m", "unittest", "-b", *(f"tests.test_{name}" for name in MODULES))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-ref", default="2.x", help="Local integration branch or PR base SHA")
    args = parser.parse_args()
    try:
        with tempfile.TemporaryDirectory() as tmp:
            run_gate(args.base_ref, Path(tmp).resolve())
    except subprocess.CalledProcessError as error:
        return error.returncode
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
