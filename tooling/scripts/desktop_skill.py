"""Project the source guidance into a single file-limited Desktop/Web Skill."""

from __future__ import annotations

import re
from pathlib import Path

from tooling.scripts.audit_skill_resource_links import audit_package_resource_links

DESKTOP_SKILL_FILE_BUDGET = 180

# Only prose templates are combined. Keep packet, tabular and capability-map
# paths standalone. Unknown or custom templates are never silently discarded.
TEMPLATE_GROUPS = {
    "framing": "idea-funnel boundary-review implementation-intent research-proposal-template",
    "continuity": "research-state decision-log stage-handoff stage-summary",
    "review": "solo-task-packet solo-self-review duo-review-report disagreement-matrix",
    "evidence": "writing-claim-map evidence-ledger citation-risk-report quality-gate-report",
    "discovery": "protocol-template search-diagnostics literature-map",
    "submission": "cover-letter submission-checklist disclosures",
    "design": "instruments preregistration-template method-diagnostic-report validity-threat-matrix",
}

CARD = re.compile(r"`(skills/[A-Z]_[a-z_]+/([a-z0-9-]+)\.md)`")
TEMPLATE = re.compile(r"(?<![\w/.-])(`?)templates/([a-z0-9-]+)\.md\1(?![\w.-])")


def check_desktop_budget(root: Path, subject: str) -> None:
    count = sum(path.is_file() for path in root.rglob("*"))
    if count > DESKTOP_SKILL_FILE_BUDGET:
        raise ValueError(
            f"Claude Desktop {subject} skill package has {count} files, "
            f"limit is {DESKTOP_SKILL_FILE_BUDGET}"
        )


def include_linked_templates(root: Path, source: Path) -> None:
    """Complete a focused package from literal form links, never from arbitrary paths."""
    missing = {link.target for link in audit_package_resource_links(root)
               if link.target.startswith("templates/")}
    capability_map = root / "standards/mcp-agent-capability-map.yaml"
    if capability_map.is_file():
        for target in re.findall(r'"(templates/[^"\n]+)"', capability_map.read_text(encoding="utf-8")):
            if not (root / target).is_file():
                missing.add(target)
    for target in sorted(missing):
        if not re.fullmatch(r"templates/[a-z0-9-]+\.(?:md|csv|json)", target):
            raise ValueError(f"Invalid focused template link: {target}")
        template = source / Path(target).name
        dest = root / target
        if source.is_symlink() or template.is_symlink() or not template.is_file():
            raise ValueError(f"Missing or unsafe focused template: {target}")
        if dest.parent.is_symlink():
            raise ValueError(f"Unsafe focused template directory: {dest.parent}")
        dest.parent.mkdir(exist_ok=True)
        with dest.open("xb") as out:
            out.write(template.read_bytes())


def _group_templates(root: Path) -> dict[str, str]:
    destinations = {}
    for group, names in TEMPLATE_GROUPS.items():
        templates = [root / "templates" / f"{name}.md" for name in names.split()]
        present = [path for path in templates if path.is_file()]
        if len(present) < 2:
            continue
        target = f"templates/sets/{group}.md"
        book = root / target
        book.parent.mkdir(parents=True, exist_ok=True)
        with book.open("xb") as out:
            out.write(f"# {group.replace('-', ' ').title()} templates\n".encode())
            for path in present:
                if path.is_symlink():
                    raise ValueError(f"Unexpected template symlink: {path}")
                destinations[path.stem] = target
                out.write(f"\n## Template {path.stem}\n\n".encode())
                out.write(path.read_bytes())
                out.write(f"\n<!-- end {path.stem} -->\n".encode())
        for path in present:
            path.unlink()
    return destinations


def _entry_sections(workflow: Path) -> tuple[str, str, str]:
    """Use the same guard, intent choices and write rules as the shared Skill."""
    core = (workflow / "SKILL.md").read_text(encoding="utf-8")
    principles = core[core.index("## Reply only comes first"):core.index("## Goals and evidence")]
    routing = core[core.index("## Route by intent"):core.index("## Evidence and review when applicable")]
    persistence = core[core.index("## Tools and persistence"):core.index("On continuation reuse")]
    provider_limit = (
        "This package alone cannot search OpenAlex, Semantic Scholar, Crossref, PubMed, and arXiv. "
        "Do not use `qiongli_collect_evidence` to judge built-in literature provider configuration. "
        "Platform-native search alone is `native_only`, not `provider_connected`. "
        "Use `strategy_only` if no provider MCP/MCPB and no platform-native search is available. "
        "Work from supplied sources or draft a strategy and do not claim review-grade external "
        "provider or native-search coverage."
    )
    return principles.strip(), routing.strip(), persistence.strip() + "\n\n" + provider_limit


def compact_core_desktop(root: Path, source_skills: Path, workflow: Path) -> None:
    """Only operate on the newly staged core package, never on the source."""
    # This flavor deliberately omits individual cards. Give it a usable route
    # to each method instead of shipping links to those missing cards.
    core = root / "skills-core.md"
    summary = (root / "skills-summary.md").read_text(encoding="utf-8")
    sections = {}
    routes = []
    for relative, name in CARD.findall(summary):
        card = source_skills / Path(relative).relative_to("skills")
        if card.is_symlink() or not card.resolve().is_relative_to(source_skills.resolve()):
            raise ValueError(f"Invalid Desktop card source: {relative}")
        text = card.read_text(encoding="utf-8")
        choices = text.partition("\n## When to Use\n")[2].partition("\n## ")[0].strip()
        if not choices or name in sections.values():
            raise ValueError(f"Empty or duplicate Desktop scenario: {relative}")
        sections[relative] = name
        routes.append(f"## {name}\n\n{choices}")
    if not sections:
        raise ValueError("No scenarios in Desktop skills-summary.md")

    destinations = _group_templates(root)
    with core.open("a", encoding="utf-8") as out:
        out.write("\n" + "\n\n".join(routes) + "\n")
    _template_index(core, destinations)
    entry = root / "SKILL.md"
    instructions = entry.read_text(encoding="utf-8")
    header = instructions.split("\n## ", 1)[0]
    # The legacy assembler's hard-coded command menu omits newer shortcuts.
    # Use the shared selector before projecting card links to the core digest.
    principles, routing, persistence = _entry_sections(workflow)
    entry.write_text("\n\n".join([
        header.rstrip(), principles, routing,
        "## Core Workflow Map",
        "Use the selected scenario in `skills-core.md` and only the relevant guide "
        "or form section. Locate a grouped template by its Template heading and "
        "end marker. Keep the requested project output path.",
        "When adaptive refinement is enabled in `SUBJECT_MANIFEST.json`, use Runtime "
        "Subject Refinement in `references/platform-routing.md`. Keep borrowed methods temporary.",
        persistence,
    ]) + "\n", encoding="utf-8")
    _project_links(root, sections, destinations)

    missing = audit_package_resource_links(root)
    if missing:
        raise ValueError(f"Unresolved Desktop resource: {missing[0]}")


def _template_index(core: Path, destinations: dict[str, str]) -> None:
    with core.open("a", encoding="utf-8") as out:
        out.write("\n## Template index\n\n")
        for target in sorted(set(destinations.values())):
            names = [name for name, path in destinations.items() if path == target]
            out.write(f"- `{target}` · {', '.join(names)}\n")


def _project_links(root: Path, sections: dict[str, str], destinations: dict[str, str]) -> None:
    def card_link(match: re.Match) -> str:
        if match[1] not in sections:
            return match[0]  # Allow the resource audit to flag unknown links.
        return f"`skills-core.md` (§ {sections[match[1]]})"

    def template_link(match: re.Match) -> str:
        name = match[2]
        if name not in destinations:
            return match[0]
        return f"`{destinations[name]}` (Template {name})"

    for path in root.rglob("*.md"):
        if "templates" in path.relative_to(root).parts:
            continue  # Preserve the exact contents of reusable templates.
        text = path.read_text(encoding="utf-8")
        # An explicit optional check is applicable only with its local overlay.
        updated = re.sub(
            r"(?m)^Optional subject check · `(skills/[A-Z]_[a-z_]+/[a-z0-9-]+\.md)` .*\n\n",
            lambda m: m[0] if (root / m[1]).is_file() else "",
            text,
        )
        updated = CARD.sub(card_link, updated)
        updated = TEMPLATE.sub(template_link, updated)
        if updated != text:
            path.write_text(updated, encoding="utf-8")


def _focus_standards(root: Path) -> None:
    """Project the bundled indexes without requiring PyYAML in the ZIP fallback."""
    # Only the two skill inventories are package-specific. Keep task wiring,
    # output paths and boundary notes (including historical subflows) intact.
    path = root / "standards/mcp-agent-capability-map.yaml"
    if path.exists():
        text = path.read_text(encoding="utf-8")
        start = text.index("\nskill_registry:\n")
        end = text.index("\nskill_boundary_notes:\n", start)
        catalog = text[text.index("\nskill_catalog:\n", start):end]
        records = re.split(r"(?m)(?=^  [a-z0-9-]+:$)", catalog)[1:]
        selected = {}
        for record in records:
            name = record.split(":", 1)[0].strip()
            link = re.search(r'^    file: "(skills/[A-Z]_[a-z_]+/[a-z0-9-]+\.md)"$', record, re.M)
            if not link or Path(link[1]).stem != name:
                raise ValueError(f"Invalid capability card: {name}")
            if (root / link[1]).is_file():
                selected[name] = record.rstrip()
        summary = (root / "skills-summary.md").read_text(encoding="utf-8")
        for relative, name in CARD.findall(summary):
            if name not in selected:
                raise ValueError(f"Missing focused scenario: {relative}")
        inventory = "".join(f'  - "{name}"\n' for name in selected)
        entries = "\n".join(selected.values())
        path.write_text(text[:start] + f"\nskill_registry:\n{inventory}\nskill_catalog:\n{entries}\n"
                        + text[end:], encoding="utf-8")

    # The focused manifest disables adaptive loading. Its runtime asset
    # directories are absent. Retain the decision and persistence rules.
    contract = root / "standards/subject-refinement-contract.yaml"
    if contract.exists():
        text = contract.read_text(encoding="utf-8")
        for key in ("overlays", "subject_skills", "method_lenses"):
            text = re.sub(rf"(?m)^{key}:\n(?:  .*\n)+", key + ": {}\n", text)
        contract.write_text(text, encoding="utf-8")


def _focus_entry(root: Path, workflow: Path) -> None:
    entry = root / "SKILL.md"
    text = entry.read_text(encoding="utf-8")
    # The frozen assembler assumes automatic subject refinement and a 1.x
    # provider setup. Neither is available in a standalone focused package.
    text = re.sub(r"(?ms)^## Runtime Subject Refinement\n.*?(?=^## |\Z)", "", text)
    if not (root / "references/discipline-guidance.md").is_file():
        entry.write_text(text, encoding="utf-8")
        return

    principles, routing, persistence = _entry_sections(workflow)
    header = text.split("\n## ", 1)[0]
    mapping = re.search(r"(?ms)^## [^\n]+ Workflow Map\n.*?(?=^## |\Z)", text)
    if not mapping:
        raise ValueError("Missing focused workflow map")
    profiles = sorted((root / "skills/domain-profiles").glob("*.yaml"))
    auditors = sorted((root / "skills").glob("*/*-auditor.md"))
    checks = [p for p in auditors if p.stem != "reproducibility-auditor"]
    routes = [
        header.rstrip(), "",
        principles, "", routing, "",
        "Use only the relevant local profile or reviewer check for the selected card.", "",
        *(f"- `{p.relative_to(root).as_posix()}`" for p in profiles + checks),
        "",
        "Keep the project subject fixed when borrowing a method. If a neighboring profile is "
        "absent, say so and consult only its field in `references/discipline-guidance.md`. "
        "For profile selection see Subject Domain Packs in `references/platform-routing.md`.",
    ]
    if (root / "templates/sets").is_dir():
        routes.extend(["", "Find grouped forms in the Template index in `skills-core.md`. "
                       "Read the named section and keep the requested project output path."])
    routes.extend([
        "", mapping[0].strip(), "",
        persistence, "",
    ])
    entry.write_text("\n".join(routes) + "\n", encoding="utf-8")


def focus_subject(root: Path, workflow: Path, source_templates: Path, *, desktop: bool) -> None:
    """Finish a staged focused subject without importing another subject's assets."""
    _focus_standards(root)
    include_linked_templates(root, source_templates)
    destinations = _group_templates(root) if desktop else {}
    if destinations:
        _template_index(root / "skills-core.md", destinations)
    _focus_entry(root, workflow)
    _project_links(root, {}, destinations)
    missing = audit_package_resource_links(root)
    if missing:
        raise ValueError(f"Unresolved focused resource: {missing[0]}")
