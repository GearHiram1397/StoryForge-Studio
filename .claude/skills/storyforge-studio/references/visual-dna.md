# Visual DNA

How you build the permanent, inheritable visual fingerprint that locks a character or asset's look across every illustration — one file per locked asset at `visual-dna/<asset>.md`.

The character profile (`character-bible.md`) is the law in human language. The Visual DNA is that law compiled into something a generation model obeys: a dense, exact block of values that gets pasted **verbatim** into every prompt for that asset. If the profile is who they are, the Visual DNA is the non-negotiable specification of how they render.

## When you create one

The moment an asset is LOCKED (a character, a key prop, a recurring creature, a hero location). No lock, no Visual DNA. One file per locked asset. Build it from the locked profile while the decisions are fresh.

## What goes in the block

Each field below has one job: remove ambiguity so the model can't reinvent the asset. Use concrete values — hex codes, ratios, named materials. Vague Visual DNA is no DNA.

### Reference anchor
- **Reference illustrations** — paths to the approved locked renders in `assets/`. These are the ground truth. When you image-prompt, you reference these, not your memory of them.
- **One-line essence** — the asset compressed to a sentence a stranger could draw from.

### Form
- **Shape language** — the geometric grammar: angular vs. round vs. organic, and where. ("Sharp jaw and shoulders; soft hands.") Shape language is the deepest layer of recognition — get it right and small errors elsewhere forgive themselves.
- **Silhouette** — what the asset reads as in pure black, at thumbnail size. Name the distinguishing notch.
- **Facial proportions** — feature placement as ratios, not adjectives: eye-line at vertical midpoint, eye spacing = one eye-width, mouth at lower third. Lock the math.
- **Scale references** — absolute and relative size, with a named comparison ("hilt reaches her hip"). Prevents the model from drifting an object's size shot to shot.

### Surface
- **Color palette** — every identity color with a hex value and a role (hair, skin base, skin shadow, primary garment, accent, motif). This is the palette the asset is *allowed* to use. Cross-reference `color-script.md` for scene-level shifts.
- **Material definitions** — what each surface is made of and how it behaves: "field jacket = waxed cotton, matte, holds hard creases; scarf = loose-weave wool, soft falloff."
- **Texture language** — grain, weave, skin micro-texture, the level of surface noise. Must agree with the Style Bible's finish level.
- **Outline treatment** — line weight, color, where lines thicken/vanish, whether interior detail is lined or shaded. Inherit the global rule from `style-bible.md`; record the asset-specific exceptions here.

### Behavior under render
- **Rendering style** — how this asset specifically resolves within the project style (matte skin, no specular; cloth gets painterly broken edges).
- **Lighting behavior** — how the asset takes light: where it catches a rim, how skin shades (warm core / cool shadow), what stays matte, what glints. Lighting behavior is what makes the same face read consistent across a sunset shot and a candlelit one.
- **Clothing rules** — how garments fit, drape, layer, and wear; which seams and folds are canonical. Note what a wardrobe variant may and may not touch.
- **Artistic constraints** — hard rules unique to this asset ("never fully symmetrical face"; "scar always left brow, never mirrored"; "scarf always present unless scene-flagged").

### NEGATIVE prompts
A maintained list of what this asset must NEVER render as. This is half your continuity defense — it catches the model's default drift. Keep it specific and additive: every time a generation goes wrong, add the failure to this list.

## How Visual DNA is inherited

This is the mechanical heart of the system. The Visual DNA does not "inform" a prompt — it is **pasted into it, verbatim, every time**.

Your prompt for any shot is assembled as:
```
[STYLE BIBLE block]  ← global, identical for every asset in the project
+ [VISUAL DNA block for each asset in frame]  ← per-asset, verbatim
+ [SHOT-SPECIFIC direction]  ← the only part that changes: pose, expression, light, camera, context
+ [NEGATIVE prompts: style-level + per-asset]
```

Rules of inheritance:
- **Never paraphrase the DNA into a prompt.** Paraphrasing is how drift starts. Copy it.
- **Reference the locked illustrations** alongside the text block when the pipeline supports image references.
- **Only the shot-specific layer varies.** If you find yourself editing the DNA block to make a shot work, stop — you are about to silently redesign a locked asset. Either the shot direction is wrong, or you need the re-lock procedure in `character-bible.md`.
- **Multiple assets in one frame** = multiple DNA blocks stacked, plus their combined negatives. Watch for negatives that contradict across assets and resolve them explicitly.

## How it interlocks with the Style Bible

Two layers, different scope, both binding:

- **Style Bible = GLOBAL.** One per project. Defines rendering approach, line philosophy, color philosophy, lighting model, finish level for *everything*. See `style-bible.md`.
- **Visual DNA = PER-ASSET.** Defines the specific application of that global style to *this* character/prop, plus the identity facts (proportions, hex palette, marks) the style is silent on.

The Style Bible always wins on global questions (is this matte or glossy, lined or unlined). The Visual DNA fills in everything the style leaves open and may *specialize* within the style, but may never *contradict* it. If a Visual DNA needs a value that breaks the Style Bible, that's a Style Bible decision — escalate, don't quietly diverge.

## Worked example — `visual-dna/mara-vance.md`

```markdown
# Visual DNA — Mara Vance
Inherits: style-bible.md · Profile: characters/mara-vance.md
STATUS: LOCKED — 2026-06-25
Reference: assets/mara-vance_turnaround_locked.png, assets/mara-vance_face_locked.png

ESSENCE: A wiry 24-year-old with a guarded angular face, a left-brow scar,
and one rust-orange scarf she never takes off.

SHAPE LANGUAGE: Angular through skull, jaw, shoulders; soft only at hands and scarf.
SILHOUETTE: Narrow, forward-leaning; half-tied hair notch reads at thumbnail.
FACIAL PROPORTIONS: 6.25 heads tall. Eye-line at vertical midpoint of face;
  eye spacing = 1 eye-width; narrow-set, hooded; mouth at lower third; high cheekbones.

PALETTE (allowed colors only):
  - Hair:        #1A1A1F   - Skin base:   #C8A584 (cool olive undertone)
  - Skin shadow: #8A6E5A   - Jacket:      #3B3D3A (charcoal)
  - Scarf/motif: #C4622D (rust — the one warm accent)  - Eyes: #7C8B7A (grey-green)

MATERIALS:
  - Field jacket: waxed cotton, matte, holds hard creases, salt-stained at cuffs
  - Scarf: loose-weave wool, soft edge falloff, frays at ends
  - Skin: matte, no specular highlight

OUTLINE: Global thin warm-grey line (per style-bible); lines thin to nothing in lit
  planes; interior shaded, not lined.
LIGHTING BEHAVIOR: Warm core / cool shadow on skin; single rim on jaw and shoulder;
  scarf catches and holds warm light even in cool scenes; eyes stay in shadow by default.
SCALE: 168cm; jacket hem at mid-thigh; scarf wraps twice.

CONSTRAINTS:
  - Scar ALWAYS left brow, never mirrored.
  - Scarf ALWAYS present unless scene-flagged.
  - Face never fully symmetrical.
  - Hair loose ONLY when scene-flagged (loss of control).

NEGATIVE PROMPTS:
  no glossy/plastic skin, no specular skin highlights, no rounded soft jaw,
  no wide doe eyes, no symmetrical face, no scar on right brow, no missing scarf,
  no bright saturated palette, no warm secondary colors besides the rust scarf,
  no heavy uniform black outline, no anime cel-shading, no extra jewelry,
  no clean/new clothing, no smiling open-mouth (out of range)
```

Maintain the negative list as a living defense. Every time the model produces a recognizable failure, add the exact failure here so it never recurs. A mature Visual DNA's negative list is your accumulated continuity scar tissue — protect it.
