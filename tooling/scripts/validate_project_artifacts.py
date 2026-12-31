#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections.abc import Iterable
from dataclasses import dataclass, field
from functools import cache
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[2]
PYTHON_SOURCE_ROOT = REPO_ROOT / "packages" / "python-qiongli" / "src"
for import_root in (PYTHON_SOURCE_ROOT, REPO_ROOT):
    if str(import_root) not in sys.path:
        sys.path.insert(0, str(import_root))

from scripts.audit_literature_search_quality import (
    LiteratureSearchQualityResult,
    audit_literature_search_quality,
)
from qiongli.source_layout import RepoLayout


@dataclass
class ValidationReport:
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    passed: int = 0

    def check(self, condition: bool, pass_msg: str, fail_msg: str) -> None:
        if condition:
            self.passed += 1
            print(f"[PASS] {pass_msg}")
            return
        self.errors.append(fail_msg)
        print(f"[FAIL] {fail_msg}")

    def warn(self, condition: bool, pass_msg: str, warn_msg: str) -> None:
        if condition:
            self.passed += 1
            print(f"[PASS] {pass_msg}")
            return
        self.warnings.append(warn_msg)
        print(f"[WARN] {warn_msg}")


def extract_top_level_section(content: str, key: str) -> str:
    match = re.search(rf"^{re.escape(key)}:\s*\n", content, flags=re.MULTILINE)
    if not match:
        return ""
    start = match.end()
    tail = content[start:]
    next_key = re.search(r"^[A-Za-z0-9_]+:\s*", tail, flags=re.MULTILINE)
    if not next_key:
        return tail
    return tail[: next_key.start()]


def extract_nested_section(block: str, key: str, indent: int) -> str:
    match = re.search(
        rf"^\s{{{indent}}}{re.escape(key)}:\s*\n",
        block,
        flags=re.MULTILINE,
    )
    if not match:
        return ""
    start = match.end()
    tail = block[start:]
    next_key = re.search(
        rf"^\s{{{indent}}}[A-Za-z0-9_-]+:\s*",
        tail,
        flags=re.MULTILINE,
    )
    if not next_key:
        return tail
    return tail[: next_key.start()]


def parse_yaml_scalar(block: str, key: str, indent: int) -> str:
    match = re.search(
        rf"^\s{{{indent}}}{re.escape(key)}:\s*(.+?)\s*$",
        block,
        flags=re.MULTILINE,
    )
    if not match:
        return ""
    value = match.group(1).strip()
    if (value.startswith('"') and value.endswith('"')) or (
        value.startswith("'") and value.endswith("'")
    ):
        return value[1:-1]
    return value


def parse_yaml_list(section: str, item_indent: int) -> list[str]:
    values: list[str] = []
    for raw in re.findall(
        rf"^\s{{{item_indent}}}-\s*(.+?)\s*$",
        section,
        flags=re.MULTILINE,
    ):
        item = raw.strip()
        if (item.startswith('"') and item.endswith('"')) or (
            item.startswith("'") and item.endswith("'")
        ):
            item = item[1:-1]
        values.append(item)
    return values


def normalize_topic(topic: str) -> str:
    normalized = re.sub(r"[^a-z0-9]+", "-", topic.strip().lower())
    return normalized.strip("-")


def read_contract(repo_root: Path) -> str:
    contract_path = RepoLayout(repo_root).standards / "research-workflow-contract.yaml"
    return contract_path.read_text(encoding="utf-8")


def load_artifact_root(contract: str) -> str:
    artifacts = extract_top_level_section(contract, "artifacts")
    return parse_yaml_scalar(artifacts, "root", indent=2) or "RESEARCH/[topic]/"


def load_task_outputs(contract: str, task_id: str) -> list[str]:
    task_section = extract_top_level_section(contract, "task_catalog")
    match = re.search(
        rf"^\s{{2}}{re.escape(task_id)}:\n((?:^\s{{4}}.*\n?)+)",
        task_section,
        flags=re.MULTILINE,
    )
    if not match:
        raise ValueError(f"Task ID not found in contract task_catalog: {task_id}")
    outputs_section = extract_nested_section(match.group(1), "outputs", indent=4)
    outputs = parse_yaml_list(outputs_section, item_indent=6)
    if not outputs:
        raise ValueError(f"Task {task_id} has no outputs configured in contract")
    return outputs


def load_task_dependencies(contract: str, task_id: str) -> dict[str, list[str]]:
    dependency_section = extract_top_level_section(contract, "dependency_catalog")
    if not dependency_section:
        return {
            "prerequisites_all": [],
            "prerequisites_any": [],
            "recommended_prerequisites": [],
            "recommended_next": [],
        }
    match = re.search(
        rf"^\s{{2}}{re.escape(task_id)}:\n((?:^\s{{4}}.*\n?)+)",
        dependency_section,
        flags=re.MULTILINE,
    )
    if not match:
        return {
            "prerequisites_all": [],
            "prerequisites_any": [],
            "recommended_prerequisites": [],
            "recommended_next": [],
        }
    block = match.group(1)
    return {
        "prerequisites_all": parse_yaml_list(
            extract_nested_section(block, "prerequisites_all", indent=4),
            item_indent=6,
        ),
        "prerequisites_any": parse_yaml_list(
            extract_nested_section(block, "prerequisites_any", indent=4),
            item_indent=6,
        ),
        "recommended_prerequisites": parse_yaml_list(
            extract_nested_section(block, "recommended_prerequisites", indent=4),
            item_indent=6,
        ),
        "recommended_next": parse_yaml_list(
            extract_nested_section(block, "recommended_next", indent=4),
            item_indent=6,
        ),
    }


def resolve_tasks(contract: str, tasks: Iterable[str]) -> dict[str, dict[str, list[str]]]:
    # Resolve exact IDs from the same contract as the artifact paths. An
    # unrecognized prerequisite must never disappear from a validation plan.
    catalog = extract_top_level_section(contract, "task_catalog")
    known = set(re.findall(r"^  ([A-Z][0-9]+(?:_[0-9]+)?):\s*$", catalog, re.MULTILINE))
    visiting: set[str] = set()
    resolved: dict[str, dict[str, list[str]]] = {}

    def require_known(node: str) -> None:
        if node not in known:
            raise ValueError(f"Task ID not found in contract task_catalog: {node}")

    def dfs(node: str) -> None:
        require_known(node)
        if node in resolved:
            return
        if node in visiting:
            raise ValueError(f"Cycle detected in prerequisites_all near task: {node}")
        visiting.add(node)
        spec = load_task_dependencies(contract, node)
        for prereq in spec.get("prerequisites_all", []):
            dfs(prereq)
        for alternative in spec["prerequisites_any"]:
            require_known(alternative)
        visiting.remove(node)
        resolved[node] = spec

    for task in tasks:
        dfs(task)
    return resolved


def build_task_plan(contract: str, task_id: str) -> dict[str, object]:
    resolved = resolve_tasks(contract, [task_id])
    return {
        "task_id": task_id,
        "requires_all_order": list(resolved),
        "root_dependencies": resolved[task_id],
        "any_of_requirements": [
            {"task": node, "any_of": spec["prerequisites_any"]}
            for node, spec in resolved.items() if spec["prerequisites_any"]
        ],
    }


def is_nonempty_text(path: Path) -> bool:
    try:
        content = path.read_text(encoding="utf-8")
    except OSError:
        return False
    return bool(content.strip())


def check_csv_basic(path: Path, report: ValidationReport) -> None:
    try:
        with path.open("r", encoding="utf-8", newline="") as handle:
            reader = csv.reader(handle)
            rows = list(reader)
    except OSError as exc:
        report.errors.append(f"Failed to read CSV {path}: {exc}")
        print(f"[FAIL] Failed to read CSV {path}: {exc}")
        return
    report.warn(
        len(rows) >= 2,
        f"{path.name} has at least 1 data row",
        f"{path.name} should include header + at least 1 data row",
    )
    if not rows:
        return
    header = [cell.strip().lower() for cell in rows[0] if cell.strip()]
    report.warn(
        len(header) >= 2,
        f"{path.name} header has >=2 columns",
        f"{path.name} header should have >=2 columns",
    )


def check_bibtex_basic(path: Path, report: ValidationReport) -> None:
    try:
        content = path.read_text(encoding="utf-8")
    except OSError as exc:
        report.errors.append(f"Failed to read BibTeX {path}: {exc}")
        print(f"[FAIL] Failed to read BibTeX {path}: {exc}")
        return
    keys = re.findall(r"@\w+\s*\{\s*([^,\s]+)\s*,", content)
    report.warn(
        bool(keys),
        f"{path.name} contains BibTeX entries",
        f"{path.name} should contain at least 1 BibTeX entry",
    )
    duplicates = sorted({key for key in keys if keys.count(key) > 1})
    report.check(
        not duplicates,
        f"{path.name} has no duplicate citekeys",
        f"{path.name} has duplicate citekeys: {', '.join(duplicates)}",
    )


def check_claims_evidence_map(path: Path, report: ValidationReport) -> None:
    try:
        content = path.read_text(encoding="utf-8")
    except OSError as exc:
        report.errors.append(f"Failed to read claims-evidence map {path}: {exc}")
        print(f"[FAIL] Failed to read claims-evidence map {path}: {exc}")
        return
    table_rows = [
        line
        for line in content.splitlines()
        if line.strip().startswith("|") and line.count("|") >= 3
    ]
    report.warn(
        len(table_rows) >= 3,
        f"{path.name} contains a populated table",
        f"{path.name} should include a claim-evidence table with >=1 data row",
    )


def check_prisma_flow(path: Path, report: ValidationReport) -> None:
    try:
        content = path.read_text(encoding="utf-8")
    except OSError as exc:
        report.errors.append(f"Failed to read PRISMA flow {path}: {exc}")
        print(f"[FAIL] Failed to read PRISMA flow {path}: {exc}")
        return
    numbers = re.findall(r"\b\d+\b", content)
    report.warn(
        bool(numbers),
        f"{path.name} includes numeric counts",
        f"{path.name} should include numeric counts for PRISMA tracking",
    )


def merge_literature_quality_result(
    result: LiteratureSearchQualityResult,
    report: ValidationReport,
) -> None:
    report.passed += result.passed
    for error in result.errors:
        report.errors.append(error)
        print(f"[FAIL] {error}")
    for warning in result.warnings:
        report.warnings.append(warning)
        print(f"[WARN] {warning}")


def validate_literature_stage_quality(
    project_root: Path,
    task_id: str,
    report: ValidationReport,
) -> None:
    task = task_id.strip().upper()
    if task == "B1":
        merge_literature_quality_result(
            audit_literature_search_quality(project_root, task_id=task),
            report,
        )
        return
    if task == "B3":
        validate_b3_snowball_quality(project_root, report)
        return
    if task == "B6":
        validate_b6_literature_map_quality(project_root, report)


def validate_b3_snowball_quality(project_root: Path, report: ValidationReport) -> None:
    snowball_path = project_root / "snowball_log.md"
    try:
        snowball_content = snowball_path.read_text(encoding="utf-8")
    except OSError as exc:
        report.errors.append(f"B3 failed to read snowball_log.md: {exc}")
        print(f"[FAIL] B3 failed to read snowball_log.md: {exc}")
        return

    lower_content = snowball_content.casefold()
    report.check(
        "seed" in lower_content,
        "B3 snowball_log.md records snowball seeds",
        "B3 snowball_log.md must record snowball seeds",
    )
    report.check(
        "forward" in lower_content,
        "B3 snowball_log.md records forward citation evidence",
        "B3 snowball_log.md must record forward citation evidence",
    )
    report.check(
        "backward" in lower_content,
        "B3 snowball_log.md records backward citation evidence",
        "B3 snowball_log.md must record backward citation evidence",
    )
    report.check(
        "saturation_status" in lower_content
        or "near_saturation" in lower_content
        or "saturated" in lower_content
        or "unknown_provider_failure" in lower_content,
        "B3 snowball_log.md records saturation status",
        "B3 snowball_log.md must record saturation_status",
    )

    dedup_path = project_root / "dedup_log.csv"
    try:
        with dedup_path.open("r", encoding="utf-8", newline="") as handle:
            reader = csv.DictReader(handle)
            header = set(reader.fieldnames or [])
            rows = list(reader)
    except OSError as exc:
        report.errors.append(f"B3 failed to parse dedup_log.csv: {exc}")
        print(f"[FAIL] B3 failed to parse dedup_log.csv: {exc}")
        return

    required_dedup_fields = {
        "candidate_record_id",
        "canonical_record_id",
        "decision",
        "match_basis",
    }
    report.check(
        required_dedup_fields.issubset(header),
        "B3 dedup_log.csv has reconciliation fields",
        (
            "B3 dedup_log.csv must include reconciliation fields: "
            + ", ".join(sorted(required_dedup_fields))
        ),
    )
    report.check(
        bool(rows) or "no duplicate" in lower_content or "dedup" in lower_content,
        "B3 artifacts record dedup reconciliation",
        "B3 artifacts must record dedup reconciliation decisions or an explicit no-duplicates note",
    )


def validate_b6_literature_map_quality(project_root: Path, report: ValidationReport) -> None:
    map_path = project_root / "literature" / "literature_map.md"
    try:
        content = map_path.read_text(encoding="utf-8")
    except OSError as exc:
        report.errors.append(f"B6 failed to read literature/literature_map.md: {exc}")
        print(f"[FAIL] B6 failed to read literature/literature_map.md: {exc}")
        return
    headings = {
        match.group(1).strip().casefold()
        for match in re.finditer(r"^##\s+(.+?)\s*$", content, flags=re.MULTILINE)
    }
    for section in ("Included Studies", "Concept Streams", "Evidence Gaps"):
        report.check(
            section.casefold() in headings,
            f"B6 literature_map.md includes {section}",
            f"B6 literature_map.md must include section: {section}",
        )


def output_owners(contract: str, tasks: Iterable[str]) -> dict[str, list[str]]:
    """Index exact contract paths once, in task order. A trailing slash denotes a directory."""
    owners: dict[str, list[str]] = {}
    for task in dict.fromkeys(tasks):
        for path in load_task_outputs(contract, task):
            owners.setdefault(path, []).append(task)
    return owners


def read_draft_rules(contract: str, rubric: str) -> dict[str, tuple[list[str], list[str], str]]:
    """The shipped decision table owns draft exceptions. All other paths stay separate."""
    header = "## Choose saved outputs\n"
    if rubric.count(header) != 1:
        raise ValueError("Missing or duplicate draft output guidance")
    section = rubric.partition(header)[2].partition("\n## ")[0]
    rules = {}
    for line in section.splitlines():
        if not line.startswith("|") or line.startswith(("| Task |", "|---")):
            continue
        task, main, sections, trigger = line.strip("| ").split(" | ")
        paths = load_task_outputs(contract, task)
        primary = main.replace("`", "").split(", ")
        inside = [] if sections == "—" else sections.replace("`", "").split(", ")
        named = primary + inside
        if (task in rules or len(set(named)) != len(named) or not set(named) <= set(paths)
                or (inside and (len(primary) != 1 or not all(p.endswith(".md") for p in named)))
                or not trigger or (trigger == "—") != (set(paths) == set(named))):
            raise ValueError(f"Invalid draft output rule for {task}")
        rules[task] = primary, inside, trigger
    if not rules:
        raise ValueError("Empty draft output guidance")
    return rules


def plan_draft_outputs(
    contract: str,
    rubric: str,
    tasks: list[str],
    include: Iterable[str] = (),
    only: Iterable[str] = (),
) -> dict[str, object]:
    """Plan requested deliverables only. Never read a project or return a validation verdict."""
    tasks = list(dict.fromkeys(tasks))
    rules = read_draft_rules(contract, rubric)
    owners = output_owners(contract, tasks)
    extra, narrow = set(include), set(only)
    if extra and narrow:
        raise ValueError("Choose additional files or only named files")
    unknown = (extra | narrow) - owners.keys()
    if unknown:
        raise ValueError(f"Output outside the selected tasks: {sorted(unknown)}")
    if narrow and any(not any(t in owners[path] for path in narrow) for t in tasks):
        raise ValueError("Name at least one output per selected task")

    # One independent consumer takes precedence over an embedded or optional use.
    separate = extra | narrow
    sections = {}
    triggers = {}
    if not narrow:
        for task in tasks:
            paths = [path for path, ids in owners.items() if task in ids]
            primary, inside, trigger = rules.get(task, (paths, [], "—"))
            separate.update(primary)
            for path in inside:
                sections[path] = primary[0]
            if trigger != "—":
                triggers[task] = trigger
    return {
        "mode": "draft",
        "tasks": tasks,
        "separate": [path for path in owners if path in separate],
        "sections": {p: parent for p, parent in sections.items() if p not in separate},
        "on_demand": [] if narrow else [p for p in owners if p not in separate and p not in sections],
        "triggers": triggers,
    }


def validate_task_outputs(
    contract: str, project_root: Path, tasks: str | list[str], report: ValidationReport,
) -> None:
    if isinstance(tasks, str):
        tasks = [tasks]
    resolved = resolve_tasks(contract, tasks)
    owners = output_owners(contract, resolved)

    @cache
    def present(path: str) -> bool:
        target = project_root / path
        return target.is_dir() if path.endswith("/") else target.is_file()

    # Alternatives stay alternatives. A shared output does not activate another task.
    for node, spec in resolved.items():
        options = spec["prerequisites_any"]
        if options:
            report.check(
                any(all(present(path) for path in load_task_outputs(contract, opt)) for opt in options),
                f"{node} prerequisites_any satisfied",
                f"{node} prerequisites_any missing (need any of: {', '.join(options)})",
            )

    for path, contributors in owners.items():
        label = ", ".join(contributors)
        kind = "dir" if path.endswith("/") else "file"
        exists = present(path)
        report.check(exists, f"{label} output {kind} exists: {path}", f"{label} missing output {kind}: {path}")
        if not exists:
            continue
        target = project_root / path
        if kind == "dir":
            try:
                populated = any(target.iterdir())
            except OSError:
                populated = False
        else:
            populated = is_nonempty_text(target)
        report.warn(populated, f"{label} output {kind} non-empty: {path}",
                    f"{label} output {kind} appears empty: {path}")

    for node in resolved:
        validate_literature_stage_quality(project_root, node, report)

    recommended = dict.fromkeys(rec for task in tasks for rec in resolved[task]["recommended_prerequisites"])
    for rec in recommended:
        try:
            paths = load_task_outputs(contract, rec)
        except ValueError:
            continue
        missing = [path for path in paths if not present(path)]
        report.warn(
            not missing,
            f"Recommended prerequisite complete: {rec}",
            f"Recommended prerequisite incomplete: {rec} (missing {', '.join(missing)})",
        )


def validate_content_quality(project_root: Path, report: ValidationReport) -> None:
    # Heuristic, deterministic checks (warnings by default).
    checks = {
        "search_results.csv": check_csv_basic,
        "bibliography.bib": check_bibtex_basic,
        "manuscript/claims_evidence_map.md": check_claims_evidence_map,
        "screening/prisma_flow.md": check_prisma_flow,
    }
    for rel_path, checker in checks.items():
        target = project_root / rel_path
        if target.exists() and target.is_file():
            checker(target, report)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Deterministic validator for RESEARCH/[topic]/ artifacts against the workflow contract."
    )
    parser.add_argument("--cwd", type=Path, help="Project working directory for validation")
    parser.add_argument("--topic", help="Topic slug/name for validation (maps to RESEARCH/[topic]/)")
    parser.add_argument("--plan", action="store_true", help="Preview ordinary draft paths without accessing a project")
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument("--include-output", action="append", default=[], help="Also plan this exact path separately")
    selection.add_argument("--only-output", action="append", default=[], help="Plan only named paths (repeatable)")
    parser.add_argument("--task-id", action="append", required=True, help="Task ID to validate. Repeat for shared outputs.")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Treat warnings as failures (use for submission gates)",
    )
    parser.add_argument(
        "--json",
        dest="json_output",
        action="store_true",
        help="Emit a JSON summary at the end (in addition to logs)",
    )
    args = parser.parse_args()

    task_ids = [task.strip().upper() for task in args.task_id]
    contract = read_contract(REPO_ROOT)
    if args.plan:
        if args.strict or args.cwd is not None or args.topic is not None:
            parser.error("--plan cannot be combined with project validation or --strict")
        rubric = RepoLayout(REPO_ROOT).workflow / "references/academic-output-rubric.md"
        try:
            plan = plan_draft_outputs(contract, rubric.read_text(encoding="utf-8"), task_ids,
                                      args.include_output, args.only_output)
        except (OSError, ValueError) as exc:
            parser.error(str(exc))
        if args.json_output:
            print(json.dumps(plan, ensure_ascii=False, indent=2))
        else:
            print("Draft preview only. Formal requirements and write permissions remain unchanged.")
            for path in plan["separate"]:
                print(f"  Separate  {path}")
            for path, parent in plan["sections"].items():
                print(f"  Section   {path} -> {parent}")
            for path in plan["on_demand"]:
                print(f"  On demand {path}")
            for task, trigger in plan["triggers"].items():
                print(f"  {task}  {trigger}")
        return 0
    if args.include_output or args.only_output:
        parser.error("Output selection requires --plan")
    if args.cwd is None or args.topic is None:
        parser.error("Validation requires --cwd and --topic")

    report = ValidationReport()
    cwd = args.cwd if args.cwd.is_absolute() else (Path.cwd() / args.cwd)
    topic = normalize_topic(args.topic)
    artifact_root = load_artifact_root(contract)
    project_root = cwd / artifact_root.replace("[topic]", topic)
    report.check(
        project_root.exists() and project_root.is_dir(),
        f"Project root exists: {project_root}",
        f"Project root missing: {project_root}",
    )
    if report.errors:
        return finalize(report, strict=args.strict, json_output=args.json_output)

    try:
        validate_task_outputs(contract, project_root, task_ids, report)
    except ValueError as exc:
        report.errors.append(str(exc))
        print(f"[FAIL] {exc}")
        return finalize(report, strict=args.strict, json_output=args.json_output)

    validate_content_quality(project_root, report)

    return finalize(report, strict=args.strict, json_output=args.json_output)


def finalize(report: ValidationReport, strict: bool, json_output: bool) -> int:
    blocked_by_warnings = bool(strict and report.warnings)
    effective_errors = list(report.errors)
    if blocked_by_warnings:
        effective_errors.extend(f"[strict-warning] {warning}" for warning in report.warnings)
    verdict = "BLOCK" if effective_errors else "PASS"
    exit_code = 1 if verdict == "BLOCK" else 0

    print("")
    print("=== Project Artifact Validator Summary ===")
    print(f"Verdict: {verdict}")
    print(f"Passed checks: {report.passed}")
    print(f"Warnings: {len(report.warnings)}")
    print(f"Errors: {len(report.errors)}")
    if strict:
        print(f"Strict mode: {'ON (warnings are blocking)' if blocked_by_warnings else 'ON'}")

    if json_output:
        payload = {
            "verdict": verdict,
            "passed": report.passed,
            "strict": strict,
            "blocked_by_warnings": blocked_by_warnings,
            "warnings": report.warnings,
            "errors": report.errors,
            "effective_errors": effective_errors,
        }
        print("")
        print(json.dumps(payload, ensure_ascii=False, indent=2))

    return exit_code


if __name__ == "__main__":
    sys.exit(main())
