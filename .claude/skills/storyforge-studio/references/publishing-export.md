# Publishing & Export

Take a project from locked Bibles to format-correct, deliverable files. Two jobs: prepare illustrations to each publishing format's hard specs, and compile the working Bibles into the structured deliverables that live in `storyforge/exports/`.

## Publishing: format specs

Every format has non-negotiable physical and digital constraints. Decide the target format *before* finalizing aspect ratios — re-cropping a locked illustration is expensive and risks breaking composition. Set the format in `project-profile.md` and propagate its aspect ratio into `camera-guide.md` so shots are framed correctly from the start.

Print rules that recur: render at **300 DPI** at final trim size, add **bleed** (commonly 0.125 in / 3 mm) on any edge art runs to, keep text and key subjects inside the **safe area** (typically 0.25–0.375 in from trim), and deliver print in **CMYK** (or sRGB only if the printer requests RGB-managed). Digital/screen formats use **sRGB** and pixel dimensions, no bleed.

- **Children's picture book** — typical 8×8, 8.5×8.5, 10×8 in; full-bleed spreads common, so design across the gutter and keep faces/text out of the central gutter creep; 300 DPI CMYK; account for spread vs single-page layouts.
- **Amazon KDP** — follow KDP's trim list (e.g. 8.5×8.5 for kids); bleed 0.125 in, gutter margin scales with page count; cover built to KDP's calculated spine-width template; interior PDF/X, cover separate; sRGB or CMYK per KDP spec.
- **Graphic novel** — standard ~6.625×10.25 in trim; page grid and panel gutters consistent; 300 DPI CMYK; left/right reading; lettering on its own layer.
- **Webtoon** — vertical infinite scroll; deliver tall slices (commonly 800 px wide, sliced into ≤ ~1280–2000 px segments); sRGB, 72–150 DPI; vertical pacing, top-to-bottom reading, generous vertical breathing room between beats.
- **Manga** — ~5×7.5 in trim; typically black-and-white interiors (1-bit/grayscale, screentones), color covers; **right-to-left** reading and panel order; 600+ DPI for line/tone art.
- **Kickstarter campaign** — mixed deliverables: hero key art (16:9 and square crops for the card), reward-tier mockups, social cuts; sRGB for the page; keep a print-ready master for the funded book.
- **Art book** — large trim, premium paper; high-DPI plates, generous margins, color-managed CMYK with attention to ink coverage; full-bleed plates plus caption-safe layouts.
- **Game design doc** — screen-first sRGB; reference plates, callouts, asset specs; aspect ratios matching target platform UI.
- **Animation bible** — turnarounds, expression/pose sheets, environment sheets, color keys, ratio matching the production (e.g. 16:9 / 2.39:1); sRGB; motion notes attached.
- **Pitch deck** — 16:9 slides, sRGB; one idea per slide, hero art large, minimal text, includes logline, key art, character lineup, sample spread.
- **Illustrated novel** — text-led with spot/plate illustrations; book trim (e.g. 6×9 in); grayscale or color plates at 300 DPI CMYK; chapter-opener and inline spot conventions.

When a format reads right-to-left (manga) or vertically (webtoon), set it explicitly in `project-profile.md` so composition, eye-flow, and any in-image text are built correctly from the first prompt.

## Export: assembling deliverables into `storyforge/exports/`

Each deliverable is compiled from the working Bibles — you are not authoring new content, you are selecting, ordering, and formatting locked state into a standalone document. Compile to Markdown (and to the format's print/screen target where it's a layout artifact).

- **Complete Story Bible** — `story-bible.md` + `world-bible.md` + cast and synopsis, assembled into one navigable document.
- **Character Bible** — every `characters/<id>/` profile with its locked turnaround and Visual DNA, one section per character.
- **World Bible** — `world-bible.md` plus environment summaries and the world's rules/timeline.
- **Visual DNA Library** — every locked block from `visual-dna/`, one entry per character/asset, with reference image paths. The continuity backbone.
- **Environment Sheets** — compiled `environments/<id>.md` sheets with their wide/detail/lighting/palette panels.
- **Asset Library** — locked props/vehicles/objects from `assets/`, each with Visual DNA and references.
- **Illustration Schedule** — `illustration-plan.md` as a production table: shot id, scene, purpose, status, assigned model, due.
- **Scene List** — ordered `scenes/` index: scene id, beat, characters/environments present, shot count.
- **Prompt Library** — all `prompts/<scene>.md` collected, each carrying its INHERITS and PURPOSE headers, grouped by scene.
- **Continuity Checklist** — `continuity-log.md` distilled into a verifiable pass/fail list per recurring asset.
- **Art Direction Guide** — `style-bible.md` distilled into a one-document directive: style, line, finish, do/don't, references.
- **Color Script** — `color-script.md` as the beat-by-beat palette/lighting progression with swatches.
- **Camera Guide** — `camera-guide.md` as shot-language conventions and per-location framing rules.
- **Publishing Checklist** — the chosen format's full spec sheet turned into a tickable pre-press list (below).
- **Production Roadmap** — stage sequence, status, and remaining work across the whole project.

Compile by reading the source Bible(s), extracting only locked/approved content, ordering for a reader who lacks project context, and writing the deliverable into `storyforge/exports/`. Every deliverable should be self-contained — a collaborator should understand it without opening the working files.

## Worked example — KDP children's-book print checklist

Target: 8.5×8.5 in hardcover picture book, full-bleed spreads, via Amazon KDP.

- [ ] Trim size locked at 8.5×8.5 in and set in `project-profile.md`; `camera-guide.md` framing matches square.
- [ ] All interior art at **300 DPI** at final trim.
- [ ] **Bleed** 0.125 in added on all four outer edges of every full-bleed page.
- [ ] **Safe area:** text and key faces kept ≥ 0.375 in inside trim; nothing critical in the gutter.
- [ ] Spreads designed across the gutter; no important detail lost to gutter creep.
- [ ] Color space per KDP spec (sRGB-managed or CMYK as required); soft-proofed for ink.
- [ ] Page count even; interior assembled as a single print-ready PDF (PDF/X) in reading order.
- [ ] **Cover** built on KDP's spine-width template for the final page count and paper; front + spine + back as one file; title text rendered legibly (Ideogram pass if generated — see `prompt-generation.md`).
- [ ] Title, byline, and any in-image text spell-checked and inside safe area.
- [ ] Every illustration verified against its locked turnaround / environment sheet (`production-sheets.md`); continuity log clean.
- [ ] Final files exported to `storyforge/exports/` and the Publishing Checklist deliverable marked complete.

See also: `production-sheets.md` (the reference artifacts compiled into Character/Environment deliverables) and `prompt-generation.md` (the Prompt Library source and text-rendering for covers).
