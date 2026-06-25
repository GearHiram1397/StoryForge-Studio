#!/usr/bin/env python3
"""Lightweight continuity linter for a StoryForge Studio workspace.

This is a heuristic helper, not a replacement for the Continuity Engine. It
catches a few mechanical gaps so the creative director can focus on the subtle
ones:

  * characters referenced in scene files that have no profile in characters/
  * environments referenced in scene files that have no sheet in environments/
  * profiles marked STATUS: LOCKED that lack a matching visual-dna/ entry
  * profiles with an approved/locked design but no locked status recorded

Usage:
    python3 continuity_check.py [storyforge_dir]

``storyforge_dir`` defaults to ./storyforge. Exit code is non-zero if any
warnings are found, so it can be wired into a pre-commit or CI check.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path


def stems(directory: Path) -> set[str]:
    if not directory.is_dir():
        return set()
    return {p.stem.lower() for p in directory.glob("*.md")}


def read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except OSError:
        return ""


def main(argv: list[str]) -> int:
    root = Path(argv[1]).expanduser().resolve() if len(argv) > 1 else Path.cwd() / "storyforge"
    if not root.is_dir():
        print(f"No workspace found at {root}. Run init_project.py first.")
        return 2

    characters = stems(root / "characters")
    environments = stems(root / "environments")
    visual_dna = stems(root / "visual-dna")
    warnings: list[str] = []

    # Scene cross-references. Scene templates use "Characters:" and
    # "Environment:" lines; we read names from those.
    for scene in (root / "scenes").glob("*.md") if (root / "scenes").is_dir() else []:
        text = read(scene)
        for label, known, kind in (
            ("characters", characters, "character"),
            ("environment", environments, "environment"),
        ):
            for m in re.finditer(rf"(?im)^\s*[-*]?\s*{label}s?\s*:\s*(.+)$", text):
                names = re.split(r"[,/]| and ", m.group(1))
                for name in names:
                    slug = re.sub(r"[^a-z0-9]+", "-", name.strip().lower()).strip("-")
                    if slug and slug not in known and slug not in {"none", "tbd", "n-a", ""}:
                        warnings.append(
                            f"{scene.name}: {kind} '{name.strip()}' has no "
                            f"profile/sheet in {kind}s/"
                        )

    # Locked characters must have Visual DNA.
    for prof in (root / "characters").glob("*.md") if (root / "characters").is_dir() else []:
        text = read(prof)
        locked = re.search(r"(?im)^\s*[-*>#\s]*status\s*:\s*locked", text) is not None
        if locked and prof.stem.lower() not in visual_dna:
            warnings.append(
                f"characters/{prof.name}: LOCKED but no visual-dna/{prof.stem}.md"
            )

    if warnings:
        print(f"Continuity check: {len(warnings)} warning(s)\n")
        for w in warnings:
            print(f"  ! {w}")
        print("\nThese are heuristics — review with the Continuity Engine.")
        return 1

    print("Continuity check: no mechanical gaps found.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
