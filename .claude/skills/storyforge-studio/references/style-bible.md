# Style Bible

How you choose and document ONE unified artistic direction for the entire project — written to `style-bible.md`. This is the global look that governs every asset's Visual DNA. Decide it once, decide it well, and never let a single illustration off-style.

The Style Bible is the constitution. Every Visual DNA (`visual-dna.md`) inherits from it; every prompt opens with it. A project with a drifting style reads as amateur no matter how good the individual frames are. Your job here is to pick a direction that *serves this specific story*, write down why, and define it precisely enough that nothing can wander.

## First principle: style serves the story

Do not pick a style because it's trending or because the last project used it. Pick the one that makes *this* story's emotion land. Before you choose, answer:
- What does this story make the audience *feel*, and where?
- Is it about warmth or dread? Intimacy or scale? Memory or immediacy?
- Who is it for, and where will it live (picture book, graphic novel, animatic, marketing)?

Then choose the style whose native emotional register matches that answer. The style is an argument about the story. If you can't say what the style argues, you haven't chosen yet.

## A menu of supportable styles

Each line is what the style *says emotionally* — pick for the feeling, not the look.

- **Pixar 3D** — warm, rounded, universally readable; says "heartfelt and human, for everyone."
- **Disney (classic / CG)** — polished fairy-tale enchantment; says "timeless, safe wonder."
- **DreamWorks** — sharper, wittier, more caricatured; says "knowing, energetic, comedic edge."
- **Studio Ghibli** — soft naturalism, lived-in worlds, quiet awe; says "gentle, melancholy, the magic of the ordinary."
- **Makoto Shinkai** — hyper-detailed light, luminous skies; says "aching beauty, longing, distance."
- **Arcane** — painterly 3D over hand-textured grit; says "gorgeous, dangerous, morally heavy."
- **Spider-Verse** — comic halftone, chromatic break, kinetic; says "electric, defiant, pop-energy."
- **Anime (cel)** — clean line, flat shading, expressive; says "immediate, stylized emotion."
- **Watercolor** — soft bleeds, paper grain, light touch; says "tender, ephemeral, storybook intimacy."
- **Oil painting** — thick impasto, deep value; says "weight, history, gravitas."
- **Comic / ink** — bold line, spot blacks; says "punchy, graphic, action-forward."
- **Graphic novel** — restrained palette, mature framing; says "literary, grounded, adult."
- **Dark fantasy** — desaturated, high-contrast, ornate; says "grand, perilous, mythic."
- **Gothic** — heavy shadow, vertical, ornamental; says "dread, decay, romance of ruin."
- **Noir** — chiaroscuro, hard key, near-monochrome; says "moral fog, fate, the city at night."
- **Pixel art** — deliberate grid, limited palette; says "nostalgic, playful, retro craft."
- **Low poly** — faceted, clean, geometric; says "stylized calm, modern minimal."
- **Stylized 3D** — exaggerated proportion, clean render; says "polished play, mobile-game charm."
- **Hand-painted** — visible brush, textured; says "crafted, intimate, human hand present."
- **Semi-realistic** — believable form, kept-soft detail; says "grounded but heightened."
- **Photorealistic** — full fidelity; says "this is real, no distance, no comfort."

Recommend one. Name the runner-up and why you rejected it — the rejection clarifies the choice.

## What to document

Write each section, and after each, write **WHY** — one sentence tying the choice to the story's emotion. The WHY is not optional; it's how every downstream decision stays anchored.

- **Rendering approach** — 2D/3D/painterly/cel/hybrid; how form resolves. *WHY.*
- **Line / edge treatment** — lined or unlined; weight, color, where edges vanish. *WHY.*
- **Color philosophy** — saturation, temperature bias, contrast range, the palette's emotional logic (cross-reference `color-script.md`). *WHY.*
- **Lighting model** — key softness, contrast ratio, default temperature, how light carries mood. *WHY.*
- **Level of detail / finish** — how rendered vs. how suggested; where detail concentrates. *WHY.*
- **Texture** — grain, brush, paper, surface noise, or clean. *WHY.*
- **Influences** — two or three named anchors (films, illustrators, art books) to calibrate against. Be specific.
- **What to AVOID** — the explicit anti-style. This becomes the project-level negative prompt every Visual DNA inherits. Name the looks you will reject.

## How the Style Bible governs everything below it

- Every `visual-dna/<asset>.md` opens with `Inherits: style-bible.md`. Assets specialize within the style; they never contradict it.
- Every prompt leads with the Style Bible block, verbatim, before any per-asset DNA (see `visual-dna.md` for assembly order).
- The "What to AVOID" list is the global negative prompt, stacked under every per-asset negative.
- If an asset needs something the Style Bible forbids, that's a Style Bible amendment — make the decision at this level and log it in `continuity-log.md`. Never let one asset quietly break the global look.

## Worked example

```markdown
# Style Bible — "The Last Lamplighter"
STATUS: LOCKED — 2026-06-25
Story register: melancholy hope; intimacy against vast cold; memory.

CHOSEN STYLE: Ghibli-leaning hand-painted 2D, warmed by Shinkai-grade light.
Rejected: Pixar 3D — too rounded and reassuring; the story needs ache, not comfort.

RENDERING APPROACH: Hand-painted 2D, visible brush in environments, cleaner on faces.
  WHY: The human hand on the page mirrors a story about small acts kept alive by hand.

LINE / EDGE: Thin warm-grey line on characters, thinning to none in lit planes;
  environments unlined, defined by value.
  WHY: Soft edges keep the world tender, not graphic; nobody here is a hard outline.

COLOR PHILOSOPHY: Desaturated cool base (slate, fog, ink-blue); warmth hoarded for
  light sources and a single character motif. Low saturation, high value contrast.
  WHY: A cold world where warmth is rare and precious is the whole emotional thesis.

LIGHTING MODEL: Soft single key, warm; deep cool ambient; strong rim on figures.
  Contrast ratio high so a lit face glows against dark.
  WHY: Light is the protagonist's gift — it must read as the thing worth protecting.

DETAIL / FINISH: High detail in skies and light; figures kept softer, suggestion over
  rendering at distance.
  WHY: Directs the eye to wonder and to faces, never to clutter.

TEXTURE: Watercolor paper grain in midtones; clean in highlights.
  WHY: Texture in shadow, clarity in light — the visual grammar of the theme.

INFLUENCES: Ghibli ("Whisper of the Heart" interiors), Makoto Shinkai skies,
  illustrator-level gouache color.

AVOID (global negative): no glossy 3D render, no heavy uniform black outlines,
  no high saturation, no flat even lighting, no photorealism, no anime cel hard-shadow,
  no comic halftone, no chromatic-aberration pop, no plastic surfaces.
```

Lock the Style Bible before you lock a single character. Everything inherits from it — change it late and you invalidate every asset already built. Decide it first, decide it once.
