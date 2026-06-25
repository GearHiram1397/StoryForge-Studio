#!/usr/bin/env python3
"""Scaffold a StoryForge Studio workspace.

Creates the canonical ``storyforge/`` directory layout and seeds each top-level
document from the skill's templates. Idempotent: existing files are never
overwritten, so it is safe to re-run as a project grows.

Usage:
    python3 init_project.py [target_dir]

``target_dir`` defaults to the current working directory. The workspace is
created at ``<target_dir>/storyforge``.
"""

from __future__ import annotations

import sys
from pathlib import Path

# Directories that make up the workspace.
DIRS = [
    "characters",
    "visual-dna",
    "environments",
    "assets",
    "scenes",
    "prompts",
    "exports",
]

# Top-level documents seeded from templates/. Maps the destination filename to
# the template filename (relative to the skill's templates/ directory).
SEED_FILES = {
    "project-profile.md": "project-profile.template.md",
    "story-bible.md": "story-bible.template.md",
    "world-bible.md": "world-bible.template.md",
    "style-bible.md": "style-bible.template.md",
    "color-script.md": "color-script.template.md",
    "camera-guide.md": "camera-guide.template.md",
    "illustration-plan.md": "illustration-plan.template.md",
    "continuity-log.md": "continuity-log.template.md",
}

README = """# StoryForge Studio workspace

This directory is the single source of truth for your illustrated project.
Every Bible here is canonical: once a design is approved and locked, every
future illustration inherits it.

Layout:

- `project-profile.md`   — who this is for and what it is
- `story-bible.md`       — premise, arcs, themes, timeline, chapters
- `world-bible.md`       — geography, cultures, magic/tech, history
- `characters/`          — one locked profile per character
- `visual-dna/`          — Visual DNA per locked character/asset
- `environments/`        — one sheet per location
- `assets/`              — weapons, vehicles, props, creatures
- `style-bible.md`       — the one unified art direction
- `color-script.md`      — the emotional color journey
- `camera-guide.md`      — the project's cinematic language
- `scenes/`              — scene breakdowns per chapter
- `illustration-plan.md` — which moments get illustrated, and why
- `prompts/`             — generated, model-specific prompt sets
- `continuity-log.md`    — tracked state and flagged continuity breaks
- `exports/`             — assembled deliverables

Edit these with StoryForge Studio as your creative director. Do not redesign a
LOCKED asset without a deliberate re-lock.
"""


def main(argv: list[str]) -> int:
    target = Path(argv[1]).expanduser().resolve() if len(argv) > 1 else Path.cwd()
    ws = target / "storyforge"
    templates_dir = Path(__file__).resolve().parent.parent / "templates"

    ws.mkdir(parents=True, exist_ok=True)
    created, skipped = [], []

    for d in DIRS:
        (ws / d).mkdir(exist_ok=True)
        # Drop a .gitkeep so empty dirs survive version control.
        keep = ws / d / ".gitkeep"
        if not keep.exists():
            keep.write_text("", encoding="utf-8")

    readme = ws / "README.md"
    if readme.exists():
        skipped.append(readme)
    else:
        readme.write_text(README, encoding="utf-8")
        created.append(readme)

    for dest_name, template_name in SEED_FILES.items():
        dest = ws / dest_name
        if dest.exists():
            skipped.append(dest)
            continue
        template_path = templates_dir / template_name
        content = (
            template_path.read_text(encoding="utf-8")
            if template_path.exists()
            else f"# {dest_name.replace('.md', '').replace('-', ' ').title()}\n\n_TODO_\n"
        )
        dest.write_text(content, encoding="utf-8")
        created.append(dest)

    print(f"StoryForge workspace ready at: {ws}")
    for p in created:
        print(f"  created  {p.relative_to(target)}")
    for p in skipped:
        print(f"  skipped  {p.relative_to(target)} (already exists)")
    if not created:
        print("  (nothing new — workspace already initialized)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
