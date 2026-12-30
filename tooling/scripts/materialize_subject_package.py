#!/usr/bin/env python3
from __future__ import annotations

import argparse
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
PYTHON_SOURCE_ROOT = REPO_ROOT / "packages" / "python-qiongli" / "src"
for import_root in (PYTHON_SOURCE_ROOT, REPO_ROOT):
    if str(import_root) not in sys.path:
        sys.path.insert(0, str(import_root))

from qiongli.source_layout import RepoLayout  # noqa: E402
from qiongli.subject_materializer import (  # noqa: E402
    MaterializeOptions,
    SubjectCatalogError,
    SubjectMaterializationError,
    materialize_subject_package as assemble_subject,
)
from tooling.scripts.desktop_skill import (  # noqa: E402
    check_desktop_budget,
    compact_core_desktop,
    focus_subject,
    include_linked_templates,
)


def materialize_subject_package(options: MaterializeOptions) -> None:
    """Compose a distribution package on top of the frozen 1.x assembler."""
    assemble_subject(options)
    root = Path(options.out)
    layout = RepoLayout(options.source)
    try:
        if options.coverage == "focused" and options.subject != "core":
            bundled = layout.workflow / "templates"
            focus_subject(root, layout.workflow, bundled if bundled.is_dir() else layout.templates,
                          desktop=options.flavor == "desktop")
        if options.flavor == "desktop":
            if options.subject == "core":
                compact_core_desktop(root, layout.skills, layout.workflow)
            check_desktop_budget(root, options.subject)
    except (OSError, ValueError) as exc:
        raise SubjectMaterializationError(f"Cannot assemble {options.flavor} {options.subject}: {exc}") from exc


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Materialize a Qiongli subject-specific skill package.")
    parser.add_argument("--subject", default="core", help="Subject id to materialize (default: core).")
    parser.add_argument("--source", type=Path, default=REPO_ROOT, help="Repository or bundled payload root.")
    parser.add_argument("--out", type=Path, required=True, help="Output package directory.")
    parser.add_argument("--flavor", choices=("full", "desktop"), default="full", help="Output package flavor.")
    parser.add_argument(
        "--coverage",
        choices=("complete", "focused"),
        default="complete",
        help="Subject coverage to materialize (default: complete).",
    )
    parser.add_argument(
        "--custom-dir",
        type=Path,
        help="Optional local customization directory applied only to this materialized output.",
    )
    args = parser.parse_args(argv)

    try:
        materialize_subject_package(
            MaterializeOptions(
                source=args.source,
                out=args.out,
                subject=args.subject,
                flavor=args.flavor,
                coverage=args.coverage,
                custom_dir=args.custom_dir,
            )
        )
    except (SubjectCatalogError, SubjectMaterializationError) as exc:
        print(f"[materialize-subject] {exc}", file=sys.stderr)
        return 2

    print(f"[materialize-subject] {args.subject} -> {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
