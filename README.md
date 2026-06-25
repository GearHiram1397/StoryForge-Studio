# StoryForge Studio

A reusable **Claude Skill** that turns Claude into an AI Creative Director and
complete visual-development studio for illustrated storytelling.

StoryForge Studio is not a prompt generator. It is the art department, the
story-bible manager, the continuity engine, and the illustration pipeline of a
professional studio — built to solve the hardest problem in AI-assisted
storytelling: **keeping character identity, world logic, visual language, and
emotional impact consistent across hundreds or thousands of illustrations.**

It supports children's books, fantasy novels, graphic novels, manga, webtoons,
visual novels, narrative games, interactive fiction, storyboards, animation
pre-production, marketing illustration, and worldbuilding projects.

## What it does

- **Never starts with images.** It becomes the Creative Director first —
  interviewing the creator, challenging weak ideas, and designing visual
  *systems* instead of one-off illustrations.
- **Builds and maintains living Bibles** as the single source of truth: Story
  Bible, World Bible, Character Bible, Visual DNA, Style Bible, Environment and
  Asset libraries, Color Script, and Camera Guide.
- **Locks approved designs.** Once a character or signature asset is approved,
  its identity becomes immutable; every future image inherits its Visual DNA.
  Only pose, expression, lighting, wardrobe variant, camera, and context change.
- **Plans illustrations intelligently** — quality over quantity — then explores
  thumbnails, composes shots, and generates model-specific prompts (Midjourney,
  Flux, Stable Diffusion, GPT Image, Ideogram, Claude, and video models).
- **Enforces continuity** and critiques generated artwork before approval.
- **Exports production deliverables** and prepares print-/screen-correct files
  for publishing (KDP, webtoon, manga, art books, pitch decks, and more).

## Installation

This repository *is* the skill. The skill lives at
`.claude/skills/storyforge-studio/`.

- **Use it in this repo:** open this project with Claude Code — the skill is
  discovered automatically.
- **Use it in another project:** copy the `storyforge-studio/` directory into
  that project's `.claude/skills/` (or your personal `~/.claude/skills/`).

Then just describe your project — *"help me illustrate my children's book"*,
*"design my main character"*, *"keep my art consistent"* — and StoryForge
Studio takes it from there.

## How it's organized

```
.claude/skills/storyforge-studio/
  SKILL.md            # the creative director's operating brain (entry point)
  references/         # working methods, loaded on demand per pipeline stage
  templates/          # fill-in skeletons for every Bible/document
  scripts/            # workspace scaffolding + continuity linting
examples/
  the-lantern-fox/    # a complete worked project (see below)
```

## See it in action

[`examples/the-lantern-fox/`](examples/the-lantern-fox/) is a complete worked
project — a 14-spread children's picture book driven through the entire pipeline:
a locked character (with its three explored concepts), Visual DNA, style and
color bibles, a camera guide, a continuity log tracking the lantern's flame
states, and the climax shot rendered for **four image models that all inherit the
same locked identity**. Start with its
[`README`](examples/the-lantern-fox/README.md) and
[`prompts/sp13-first-star.md`](examples/the-lantern-fox/prompts/sp13-first-star.md).

Each project gets its own `storyforge/` workspace (scaffolded by
`scripts/init_project.py`) where all Bibles are stored and version-controlled —
so the world's identity survives across sessions and grows with the project.

## The production pipeline

```
Idea → Discovery → Story Bible → World Bible → Character Bible → Visual DNA →
Style Bible → Environments → Assets → Scene Breakdown → Illustration Planning →
Thumbnails → Prompt Generation → Review → Continuity Validation → Final → Export
```

The goal: artwork with the consistency, intentionality, and emotional power of a
professional animation studio — so the thousandth illustration still looks like
it came from the same studio that made the first.
