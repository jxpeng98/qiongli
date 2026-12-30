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


def compact_core_desktop(root: Path, source_skills: Path) -> None:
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
        out.write("\n" + "\n\n".join(routes) + "\n\n## Template index\n\n")
        for target in sorted(set(destinations.values())):
            names = [name for name, path in destinations.items() if path == target]
            out.write(f"- `{target}` · {', '.join(names)}\n")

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
        # Locked subject overrides are absent from the generic Desktop package.
        updated = re.sub(r"(?m)^Optional subject check · `skills/.*\n\n", "", text)
        updated = CARD.sub(card_link, updated)
        updated = TEMPLATE.sub(template_link, updated)
        if updated != text:
            path.write_text(updated, encoding="utf-8")

    entry = root / "SKILL.md"
    instructions = entry.read_text(encoding="utf-8").replace(
        "Use `skills/registry.yaml` as the active skill list for this subject package.",
        "Use `skills-summary.md` to select one scenario. Consult `skills/registry.yaml` "
        "only for a historical name or typed output.",
    )
    entry.write_text(
        instructions.rstrip() + "\n\nRead the selected scenario in `skills-core.md` and only the "
        "relevant section in the linked guide or form. Locate a grouped template by its "
        "Template heading and end marker. Keep the requested project output path.\n",
        encoding="utf-8",
    )

    missing = audit_package_resource_links(root)
    if missing:
        raise ValueError(f"Unresolved Desktop resource: {missing[0]}")
