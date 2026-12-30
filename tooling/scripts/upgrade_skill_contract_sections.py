#!/usr/bin/env python3
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
PYTHON_SOURCE_ROOT = REPO_ROOT / "packages" / "python-qiongli" / "src"
for import_root in (PYTHON_SOURCE_ROOT, REPO_ROOT):
    if str(import_root) not in sys.path:
        sys.path.insert(0, str(import_root))

from qiongli.source_layout import RepoLayout
from scripts.audit_skill_sections import rubric_coverage, skill_alias_paths

import yaml


RUBRIC_RULE = "- Apply `references/academic-output-rubric.md` for evidence, gaps and claim strength."
REQUIRED_SECTION_PATTERN = re.compile(r"^##\s+(.+?)\s*$", re.MULTILINE)


def _split_frontmatter(text: str) -> tuple[dict[str, object], str]:
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return {}, text
    raw = text[4:end]
    data = yaml.safe_load(raw) or {}
    if not isinstance(data, dict):
        data = {}
    return data, text[end + 5 :]


def _section_names(text: str) -> set[str]:
    return {match.group(1).split(" (", 1)[0].strip() for match in REQUIRED_SECTION_PATTERN.finditer(text)}


def _insert_before_heading(text: str, heading: str, block: str) -> str:
    pattern = re.compile(rf"^##\s+{re.escape(heading)}\s*$", re.MULTILINE)
    match = pattern.search(text)
    if not match:
        return text.rstrip() + "\n\n" + block.rstrip() + "\n"
    return text[: match.start()].rstrip() + "\n\n" + block.rstrip() + "\n\n" + text[match.start() :]


def _append_to_section(text: str, heading: str, lines: list[str]) -> str:
    pattern = re.compile(rf"^##\s+{re.escape(heading)}(?:\s+\(.+?\))?\s*$", re.MULTILINE)
    match = pattern.search(text)
    if not match:
        return text
    next_match = REQUIRED_SECTION_PATTERN.search(text, match.end())
    insert_at = next_match.start() if next_match else len(text)
    addition = "\n" + "\n".join(lines) + "\n"
    return text[:insert_at].rstrip() + addition + "\n" + text[insert_at:].lstrip()


def _artifact_lines(outputs: object) -> list[str]:
    lines: list[str] = []
    if isinstance(outputs, list):
        for item in outputs:
            if isinstance(item, dict):
                artifact = item.get("artifact")
                output_type = item.get("type", "Artifact")
                if isinstance(artifact, str) and artifact:
                    lines.append(f"- `{output_type}`: write `RESEARCH/[topic]/{artifact}`.")
            elif isinstance(item, str):
                lines.append(f"- `{item}`: write the registry-aligned artifact for this output.")
    return lines


def _input_lines(inputs: object) -> list[str]:
    lines: list[str] = []
    if isinstance(inputs, list):
        for item in inputs:
            if isinstance(item, dict):
                input_type = item.get("type", "Input")
                description = item.get("description", "Required upstream input")
                lines.append(f"- `{input_type}`: {description}")
            elif isinstance(item, str):
                lines.append(f"- `{item}`")
    return lines


def _inputs_block(frontmatter: dict[str, object]) -> str:
    lines = _input_lines(frontmatter.get("inputs"))
    if not lines:
        lines = ["- Use the upstream artifacts required by the workflow contract for this stage."]
    return "## Inputs\n\n" + "\n".join(lines)


def _output_contract_block(frontmatter: dict[str, object]) -> str:
    lines = _artifact_lines(frontmatter.get("outputs"))
    if not lines:
        lines = ["- Write the stage-appropriate artifact path defined in `references/workflow-contract.md`."]
    lines.append(RUBRIC_RULE)
    return "## Output Contract\n\n" + "\n".join(lines)


def upgrade_skill_file(path: Path) -> bool:
    original = path.read_text(encoding="utf-8")
    frontmatter, _body = _split_frontmatter(original)
    sections = _section_names(original)
    updated = original

    if "Inputs" not in sections:
        updated = _insert_before_heading(updated, "Process", _inputs_block(frontmatter))
    if "Output Contract" not in sections:
        updated = _insert_before_heading(updated, "Quality Bar", _output_contract_block(frontmatter))
    elif "academic-output-rubric.md" not in updated and not all(rubric_coverage(updated).values()):
        updated = _append_to_section(updated, "Output Contract", [RUBRIC_RULE])

    if updated == original:
        return False
    path.write_text(updated.rstrip() + "\n", encoding="utf-8")
    return True


def _skill_files(root: Path, stages: set[str] | None) -> list[Path]:
    skills_root = RepoLayout(root).skills
    aliases = skill_alias_paths(root)
    paths = sorted(path for path in skills_root.rglob("*.md") if path not in aliases)
    if stages is None:
        return paths
    return [path for path in paths if path.relative_to(skills_root).parts[0] in stages]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Mechanically add baseline skill quality contract sections.")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2], help="Repository root")
    parser.add_argument("--stages", help="Comma-separated stage directories to upgrade")
    args = parser.parse_args(argv)

    stages = {part.strip() for part in args.stages.split(",") if part.strip()} if args.stages else None
    changed = 0
    for path in _skill_files(args.root.resolve(), stages):
        if upgrade_skill_file(path):
            changed += 1
            print(f"[upgrade-skill-contract] updated {path.relative_to(args.root.resolve())}")
    print(f"[upgrade-skill-contract] changed {changed} files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
