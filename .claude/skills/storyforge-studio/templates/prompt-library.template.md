# Prompt — `<shot id>`
<!-- One file per shot in prompts/. Inherits locked identity from visual-dna/. Multi-model ready. -->

## Shot
- **Shot ID:** `<ILL-###>`
- **Scene ref:** _chapter / scene id; see scenes/_
- **Moment:** _what's happening in one line_

## Inherited Locked Assets
_Paste the Inheritance Block from each relevant visual-dna/ file. These must not drift._
- **`<character>`:** _inheritance snippet_
- **`<asset>`:** _inheritance snippet_

## Composition & Camera
- **Framing:** _shot type / angle; see camera-guide.md_
- **Layout:** _focal point, rule-of-thirds, negative space_

## Color Reference
- **Palette (hex):** `#RRGGBB`, `#RRGGBB`, `#RRGGBB` _(from color-script.md beat)_
- **Lighting / mood:** _notes_

---

## Midjourney
```
<prompt> --ar <w:h> --style <...> --v <...>
```

## Flux
```
<prompt>
```
- **Params:** _guidance, steps, sampler_

## Stable Diffusion
**Positive:**
```
<prompt>
```
**Negative:**
```
<negative prompt — pull from visual-dna negative prompts>
```
- **Params:** _model, CFG, steps, sampler, seed_

## GPT Image
```
<prompt>
```
- **Params:** _size, quality_

## Ideogram
```
<prompt>
```
- **Params:** _aspect, magic prompt on/off_

## Claude
```
<descriptive prompt / image brief>
```

## Video
```
<prompt — motion, camera move, duration>
```
- **Params:** _model, length, fps, aspect_

---
**Output:** exports/`<shot id>`_v1 &nbsp; | &nbsp; **Status:** _see illustration-plan.md_
