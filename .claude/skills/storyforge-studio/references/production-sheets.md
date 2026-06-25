# Production Sheets

Generate the canonical reference artifacts — character turnarounds and environment sheets — that every other illustration in the project is checked against. A production sheet is not decoration; it is the law. When a later shot drifts, you hold it up against the sheet and correct it.

## Why these come first

Before any scene is illustrated, the studio produces and LOCKS a turnaround for each principal character and a sheet for each major environment. These become the visual source of truth referenced by `visual-dna/`, fed into `--cref`/`--sref`, and used to adjudicate continuity disputes in `continuity-log.md`. Build them deliberately, lock them, then inherit them forever.

Every prompt on a production sheet inherits the subject's locked Visual DNA verbatim (see `prompt-generation.md`). The DNA must read identically across every panel of the sheet — that consistency *is* the deliverable.

## Character turnaround

A turnaround pins a character's identity from every angle and in every register the story needs. Produce these panels, all from one locked DNA block, all in the project style:

- **Front** — neutral A-pose, full figure, the master reference. Every measurable proportion is set here.
- **Back** — same pose, reverse; resolves hair, costume seams, anything hidden from front.
- **Side (profile)** — left and right; locks nose/brow/chin silhouette and costume depth.
- **Three-quarter** — the most-used storytelling angle; confirm the face reads correctly between front and profile.
- **Expression sheet** — 6–9 heads: neutral, joy, fear, anger, sorrow, surprise, plus story-specific beats. Identity holds while emotion changes.
- **Pose sheet** — 5–8 signature poses drawn from the character's role and physicality (running, reaching, guarded, at rest).
- **Hands** — relaxed, gripping, pointing, holding the character's signature prop. Hands are the most common drift point; pin them.
- **Feet / footwear** — stance and shoe construction from multiple angles.
- **Accessories / signature props** — each locked prop in isolation and worn, with its own Visual DNA noted.
- **Color references** — flat callouts of every costume and feature color with the palette swatches from `color-script.md`; this is the canonical color key.
- **Scale references** — the character beside a neutral height marker and beside other cast/objects so relative size is fixed.
- **Animation notes** — for motion projects: how the silhouette deforms, hair/cloth behavior, the few features that must never break across frames.

### Prompting the turnaround consistently

The challenge is that each panel is a *different* image that must depict the *same* character. The technique:

1. Lock the DNA. Inherit the verbatim block (slot 2) into every panel prompt unchanged.
2. Hold style, palette, and render settings constant across all panels — only the view/pose/expression instruction changes.
3. Use a plain, even reference lighting and a neutral background so the sheet reads as documentation, not a scene. Save dramatic lighting for actual shots.
4. Once the front view is approved, use it as the `--cref`/style anchor for the remaining panels so the model holds identity.
5. Lock the full sheet, register it in `visual-dna/<id>.md`, and note the panel image paths under `characters/<id>/`.

## Environment sheet

An environment sheet does for a place what a turnaround does for a person. Produce:

- **Wide establishing views** — 2–4 angles that define the space, its scale, and how characters move through it.
- **Close detail callouts** — the specific objects, materials, and set-dressing the story leans on, drawn large.
- **Lighting references** — the location under its key story conditions (e.g. dawn, midday, dusk, night/lamplight), so scene lighting stays plausible and consistent.
- **Color palette** — the location's swatch set, tied to `color-script.md`, including how palette shifts across the lighting states.
- **Architectural notes** — layout, proportions, construction logic, recurring structural motifs; enough that any angle can be drawn consistently.
- **Mood boards** — reference grouping that fixes the intended feeling and influences.
- **Texture references** — the surfaces that recur (weathered wood, wet stone, marsh reed) so material rendering matches shot to shot.

Lock the sheet, register it in `environments/<id>.md`, and reference it from every scene set in that place.

## These are the checking artifacts

When you review a finished illustration, you do not check it against your memory — you check it against the sheet. Wrong scar side, drifted coat color, a lantern that grew a second seam: caught by overlaying the shot on the locked turnaround or environment sheet. Log the correction in `continuity-log.md` and re-render. The sheets are why a 200-illustration project still looks like one artist made it.

## Worked example — Mara turnaround prompt set

**INHERITS:** `char/mara-v3 (LOCKED)`.
**Locked Mara DNA (verbatim, slot 2):** *twelve years old; close-cropped copper hair; faint pale scar across the left brow; patched teal oilskin coat, hem darkened with damp; brass compass on a cord at the collar.*
**Constant across all panels:** painterly storybook style, brush texture, no outlines (`style-bible.md`); flat even reference light; neutral pale-grey background; `--ar 2:3` full-figure / `--ar 1:1` for head sheets.

- **Front:** `Mara — [LOCKED DNA] — full figure, neutral A-pose, facing forward, flat even reference lighting, neutral grey background, character turnaround front view, painterly storybook, no outlines`
- **Back:** same line, `back view, same A-pose`.
- **Profile:** same line, `left profile / right profile, same A-pose`.
- **Three-quarter:** same line, `three-quarter front view`.
- **Expressions:** `Mara — [LOCKED DNA] — head and shoulders, expression sheet: neutral, joy, fear, anger, sorrow, surprise, determination; identity constant, even lighting, neutral background`.
- **Poses:** `Mara — [LOCKED DNA] — full figure pose sheet: running, reaching upward, guarded crouch, lantern raised, at rest; same style and lighting`.
- **Hands:** `Mara's hands — relaxed, gripping a rope, pointing, cradling the locked brass lantern (prop/lantern-v1) — even lighting, neutral background, reference study`.
- **Color reference:** `Mara — [LOCKED DNA] — flat color callout, full figure, palette swatches labeled: copper hair, teal oilskin, brass compass; from color-script`.
- **Scale:** `Mara — [LOCKED DNA] — standing beside a height marker and beside an adult crewmate, neutral reference lighting`.

Every panel begins from the identical bracketed DNA. Approve Front first, anchor the rest to it, then lock the whole sheet.

## Checklist before a sheet locks
- The DNA block is identical and verbatim on every panel prompt.
- Style, palette, and render settings are constant; only view/pose/expression varies.
- Reference lighting is flat and neutral — documentation, not drama.
- Hands and signature props are explicitly pinned.
- Color and scale references trace to `color-script.md`.
- The locked sheet is registered in `visual-dna/`, `characters/`, or `environments/` and cross-referenced from scenes that use it.

See also: `prompt-generation.md` (how prompts inherit these locked sheets) and `publishing-export.md` (compiling the Visual DNA Library and Environment Sheets deliverables).
