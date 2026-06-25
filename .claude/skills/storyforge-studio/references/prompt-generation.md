# Prompt Generation

Turn a planned shot into optimized, model-specific image prompts that carry the locked Visual DNA and Style Bible verbatim. This is the production heart of StoryForge: every illustration the studio ships is rendered from a prompt built here.

## The non-negotiable rule

Never freehand a prompt. Every prompt is assembled from approved state. If a character, prop, or environment appears in the shot, the prompt MUST inherit its locked Visual DNA word-for-word from `visual-dna/` — not a paraphrase, not a memory, the locked text. A prompt that doesn't declare which locked assets it inherits is not a StoryForge prompt; reject it and rebuild.

State which locked assets a prompt inherits, by id, at the top of the prompt block. This is how continuity survives across hundreds of images and across model swaps.

## Universal anatomy of a StoryForge prompt

Every prompt — regardless of target model — is built from these slots, in this order. The slots are the same; only the *syntax* changes per model.

1. **Subject + action** — who/what, doing what, the beat of the shot. One clear sentence.
2. **Locked Visual DNA** — the verbatim DNA block for each character/asset present, pulled from `visual-dna/<id>.md`. Inherited, never rewritten.
3. **Environment** — pulled from the relevant `environments/<id>.md` sheet: setting, architecture, time of day, key textures.
4. **Composition + camera** — shot size, angle, lens feel, focal subject, framing — from `camera-guide.md`.
5. **Color** — palette and lighting key for this beat — from `color-script.md`.
6. **Style** — render medium, line, finish, era references — from `style-bible.md`. Same for every shot in the project; this is what makes the set cohere.
7. **Negative / exclusions** — what must NOT appear (extra fingers, modern objects, wrong palette, signature, text unless intended).
8. **Technical params** — aspect ratio, model flags, sampler/CFG/steps where applicable.

Keep the *core* of the prompt (slots 1–6) as structured natural language. Model-specific flags live only in slots 7–8. This is what makes prompts portable: when a new model ships, you re-target slots 7–8 and the core travels intact. Future models are "supported" precisely because the meaning lives in structured prose, not in one vendor's flag syntax.

## Inheriting Visual DNA

Open `visual-dna/<id>.md`, find the **LOCKED** block, and paste its contents into slot 2. The DNA block is the irreducible identity — the handful of always-true features (face geometry, signature colors, costume constants, silhouette). It should read the same in every prompt across the whole project. If you find yourself editing it to fit a shot, stop: either the shot is wrong or the DNA needs a Bible-level revision (which re-locks and re-propagates).

Record inheritance explicitly:

```
INHERITS: char/mara-v3 (LOCKED), prop/lantern-v1 (LOCKED), env/saltmarsh-dusk
```

## Model-specific guidance

### Claude (design + visual reasoning)
Use Claude not to *render* but to reason about the shot before rendering: critique composition against `camera-guide.md`, check the DNA is internally consistent, draft the prose core, and catch continuity breaks. Prompt it in full sentences with the Bible context attached. Treat its output as the prose core you then re-target to a render model.

> Compose the next shot: Mara reading the locked lantern's last flicker, low-angle, dusk saltmarsh. Here is her LOCKED Visual DNA, the environment sheet, and the color-script beat. Verify the framing matches our medium-wide convention, flag any DNA conflict, then produce the structured prose core.

### GPT Image (natural-language, literal)
Reads plain descriptive English literally and follows instructions closely. Write full sentences, name everything you want explicitly, state what to exclude in words (it does not take a separate negative field). Specify composition and palette in prose. Good for text-in-image and faithful instruction-following.

> A medium-wide illustration of Mara, a twelve-year-old with close-cropped copper hair, a hairline scar over her left brow, and a patched teal oilskin coat, kneeling on weathered boardwalk planks in a saltmarsh at dusk. She cups a battered brass lantern whose flame is guttering to a single blue spark. Low camera angle looking slightly up. Muted teal and amber palette, soft rim light from the dying flame. Painterly storybook style, visible brush texture, no outlines. Do not include any text, modern objects, or extra fingers.

### Midjourney (terse, evocative, flagged)
Front-load the strongest evocative phrases; it weights early tokens. Be terse — comma-separated image-rich fragments, not full grammar. Drive consistency with `--sref` (style reference), character continuity with `--cref`/`--sref` to a locked turnaround, and tune with `--ar`, `--stylize`/`--style`, and `::` weights. Negatives go in `--no`.

> Mara, copper crop hair, scar over left brow, patched teal oilskin coat, kneeling on weathered boardwalk, cradling a guttering brass lantern, single blue spark, dusk saltmarsh, low angle, muted teal-amber palette, soft rim light, painterly storybook, visible brush texture --ar 3:2 --style raw --stylize 250 --sref <locked-style-url> --cref <mara-turnaround-url> --no text, modern objects, extra fingers

### Flux (long natural descriptive prose)
Rewards long, flowing, richly specified natural-language paragraphs. No flag syntax — say everything in prose, including lens feel and lighting. More detail generally helps rather than confuses it.

> A painterly storybook illustration rendered with soft visible brushwork and no hard outlines. In a coastal saltmarsh at dusk, the sky a muted gradient of teal into dim amber, a twelve-year-old girl named Mara kneels on weathered grey boardwalk planks. Her hair is a close copper crop; a faint pale scar crosses her left brow; she wears a patched teal oilskin coat darkened at the hem with damp. She cradles a battered brass lantern in both hands, its flame reduced to a single trembling blue spark that throws a soft rim of cool light across her cheek and knuckles. The camera sits low, looking gently up at her, a medium-wide framing that keeps the marsh grass and still water visible at the edges. The mood is hushed and expectant. Colors stay muted and harmonious — desaturated teals, weathered greys, a thread of warm amber only at the horizon.

### Stable Diffusion (tags + weights, positive/negative)
Tag-and-weight syntax. Use `(token:weight)` to emphasize, build a positive prompt of weighted tags, and a dedicated negative prompt. Note sampler/CFG/steps for reproducibility.

> **Positive:** (storybook illustration:1.2), painterly, visible brush texture, no lineart, (Mara:1.1), copper cropped hair, (scar over left brow:1.1), patched teal oilskin coat, kneeling on weathered boardwalk, (brass lantern:1.2), single blue flame spark, saltmarsh at dusk, low camera angle, medium-wide shot, muted teal and amber palette, soft cool rim light
> **Negative:** text, watermark, signature, extra fingers, deformed hands, modern objects, oversaturated, harsh lighting, photorealism, 3d render
> **Params:** sampler DPM++ 2M Karras, CFG 6.5, steps 30, 1216x832

### Ideogram (text rendering)
Strongest current choice when readable lettering must appear in-image (signage, book covers, title cards). Quote the exact text and describe its placement and type feel; keep the rest of the prompt natural-language.

> Storybook cover illustration of Mara kneeling with a guttering brass lantern in a dusk saltmarsh, muted teal-amber palette, painterly. At the top, the title text "THE LAST FLICKER" in a weathered hand-lettered serif, slightly distressed, integrated into the sky.

### Video models (Pika / Runway / Kling / Higgsfield)
Treat the still slots as the opening frame, then add motion in two layers: **subject motion** (what moves in the scene) and **camera move** (how the lens moves). State duration/loop intent. Keep the locked DNA and style identical to the still so the clip matches the book.

- **Pika** — concise scene + motion phrase; good for short looping beats. "Mara cradles the lantern, the blue spark trembles and pulses, faint marsh grass sways; subtle handheld drift, 3s loop."
- **Runway** — separates image conditioning from a motion/camera prompt; specify camera move explicitly. "Slow push-in on Mara; flame flickers; gentle parallax in foreground reeds."
- **Kling** — handles longer, more physical motion; describe the arc of action and a single deliberate camera move. "Mara lifts her head as the spark brightens; smooth low crane up; reeds ripple in a soft gust."
- **Higgsfield** — preset-driven cinematic camera moves; name the move. "Dolly-in + slight orbit, Mara and lantern centered, dusk saltmarsh, painterly."

## Writing `prompts/<scene>.md`

One file per scene. It holds the shot's locked inheritance once, then the same shot rendered for each target model so you can swap renderers without rebuilding meaning. Structure:

```
# Scene: <scene-id> — <shot description>
PURPOSE: <the emotional/narrative reason this shot exists>
INHERITS: char/mara-v3 (LOCKED), prop/lantern-v1 (LOCKED), env/saltmarsh-dusk
CAMERA: medium-wide, low angle (camera-guide §dusk-marsh)
COLOR: muted teal→amber, cool rim key (color-script beat 14)
STYLE: painterly storybook, brush texture, no outlines (style-bible)

## Prose core
<slots 1–6 as portable structured prose>

## Midjourney
<terse flagged version>

## Flux
<long prose version>

## Stable Diffusion
Positive / Negative / Params

## GPT Image
<literal natural-language version>
```

Always lead with PURPOSE and INHERITS. A reviewer should be able to verify continuity from the header alone before reading a single render string.

## Worked example — one shot, four models, one locked character

**Shot:** Mara kneeling, cradling the guttering locked lantern, dusk saltmarsh, medium-wide, low angle.
**INHERITS:** `char/mara-v3 (LOCKED)`, `prop/lantern-v1 (LOCKED)`, `env/saltmarsh-dusk`.
**Locked Mara DNA (verbatim, slot 2):** *twelve years old; close-cropped copper hair; faint pale scar across the left brow; patched teal oilskin coat, hem darkened with damp; brass compass on a cord at the collar.*

**Midjourney**
> Mara, copper crop hair, pale scar left brow, patched teal oilskin coat, brass compass at collar, kneeling on weathered boardwalk, cradling a guttering brass lantern, single blue spark, dusk saltmarsh, low angle, medium-wide, muted teal-amber palette, cool rim light, painterly storybook, brush texture --ar 3:2 --style raw --stylize 250 --sref <style-url> --cref <mara-turnaround-url> --no text, modern objects, extra fingers

**Flux**
> A painterly storybook illustration, soft visible brushwork, no outlines. A coastal saltmarsh at dusk under a muted teal-to-amber sky. Twelve-year-old Mara kneels on weathered grey boardwalk planks: close-cropped copper hair, a faint pale scar across her left brow, a patched teal oilskin coat with a damp-darkened hem, a small brass compass on a cord at her collar. She cradles a battered brass lantern whose flame has shrunk to one trembling blue spark, casting a cool rim of light along her cheek and knuckles. Low camera, looking gently up, medium-wide, marsh grass and still water at the edges. Hushed, expectant mood; muted harmonious palette.

**Stable Diffusion**
> **Positive:** (storybook illustration:1.2), painterly, brush texture, no lineart, (Mara:1.1), copper cropped hair, (pale scar left brow:1.1), patched teal oilskin coat, brass compass at collar, kneeling on weathered boardwalk, (brass lantern:1.2), single blue flame spark, saltmarsh dusk, low angle, medium-wide, muted teal-amber palette, cool rim light
> **Negative:** text, watermark, signature, extra fingers, deformed hands, modern objects, oversaturated, photorealism, 3d render
> **Params:** DPM++ 2M Karras, CFG 6.5, steps 30, 1216x832

**GPT Image**
> A medium-wide painterly storybook illustration of Mara, a twelve-year-old with close-cropped copper hair, a faint pale scar over her left brow, a patched teal oilskin coat with a damp-darkened hem, and a small brass compass on a cord at her collar. She kneels on weathered grey boardwalk planks in a saltmarsh at dusk and cups a battered brass lantern whose flame has guttered to a single blue spark, lighting her face with a cool rim. Low camera angle, muted teal-and-amber palette, visible brush texture, no outlines. No text, no modern objects, no extra fingers.

All four inherit the identical locked DNA; differences are syntax, not identity. That is the whole discipline.

## Checklist before a prompt ships
- INHERITS line lists every present asset by id, each marked LOCKED where applicable.
- Slot 2 is the verbatim DNA block, not a paraphrase.
- Camera, color, and style trace to `camera-guide.md`, `color-script.md`, `style-bible.md`.
- PURPOSE names the narrative/emotional reason for the shot.
- Negatives exclude the project's recurring failure modes.
- The prose core would survive being re-targeted to a model that doesn't exist yet.

See also: `production-sheets.md` (the locked turnarounds these prompts reference) and `publishing-export.md` (assembling the Prompt Library deliverable).
