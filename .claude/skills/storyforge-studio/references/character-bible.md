# Character Bible

How you build a permanent, immutable profile for every character — one file per character at `characters/<name>.md` — and the Lock Protocol that keeps that character recognizable across every illustration that follows.

A character is not a picture. It is a system: a set of identity rules that survive every pose, lighting setup, and camera angle. Your job here is to design that system, present real choices, and then LOCK it so it never silently drifts.

## When you reach this stage

You have a `story-bible.md` and at least a draft `style-bible.md`. You do NOT yet generate finished art. You explore, decide, lock. Read `visual-dna.md` next — every character you lock here gets a matching Visual DNA fingerprint built from this profile.

## The profile file — `characters/<name>.md`

Create one file per character. Fill every field below. If a field genuinely doesn't apply, write `n/a` and say why — never leave it blank, because a blank reads as "undecided" to the next stage.

### Identity
- **Name** — canonical spelling. This is the filename and the key used everywhere else.
- **Nicknames** — what other characters call them, and who uses which. (Names carry relationship; "Captain" vs "kid" tells you about the speaker.)
- **Age** — real age and apparent age if they differ.
- **Role** — protagonist / antagonist / mentor / foil. State their narrative job in one phrase.

### Physical build
- **Height** — absolute (cm) and relative ("a head shorter than Mara"). Relative matters more for staging.
- **Weight / mass feel** — wiry, heavy-set, willowy. You're describing how they occupy space, not a number on a scale.
- **Body proportions** — head-to-body ratio, limb length, the silhouette math. This is the single biggest driver of whether a character reads as the same person frame to frame. Be specific: "5.5 heads tall, long forearms, narrow shoulders."
- **Face shape** — heart / square / oval / round, jaw line, cheekbone prominence, brow weight.
- **Hair** — color, cut, texture, how it moves, default state vs. how it changes (wet, windblown, tied back).
- **Eyes** — color, shape, set (close/wide), lid weight, the default expression they rest in.
- **Skin** — tone (give an undertone, not just "tan"), texture, distinguishing marks: scars, freckles, tattoos, weathering.

### Wardrobe & gear
- **Default clothing** — the silhouette you'll draw 80% of the time. Describe layers, fit, fabric weight, palette. This is part of identity, not decoration.
- **Wardrobe variants** — named alternates (combat, formal, sleepwear, younger-self). Mark which are LOCKED and which are open.
- **Accessories** — recurring objects that read as *them*: a pendant, cracked glasses, a tally-marked wrist.
- **Weapons / tools** — design these as characters in their own right; they get their own Visual DNA if they recur.

### Interior life (this is what makes the face readable)
- **Personality** — three to five traits, each tied to how it shows on the body or face.
- **Habits / tics** — physical defaults you'll lean on for candid poses (chews a thumbnail, never sits fully back).
- **Strengths** — what they're good at, and how competence shows in posture.
- **Weaknesses** — the flaw that bends their silhouette under pressure.
- **Goals** — what they want; drives forward-leaning, active staging.
- **Fears** — what they avoid; drives recoil, closed posture, the held breath.
- **Relationships** — per other character: the dynamic, and the body language it produces when they share a frame.

### Performance & visual signature
- **Expressions** — define a baseline set (neutral, joy, fear, anger, grief, the half-smile that's uniquely theirs). Note what each does to brow, mouth, eyes. This is the actor's range.
- **Signature poses** — two or three stances that read as them from a silhouette alone.
- **Voice** — cadence, register, verbal tics. Yes, you're illustrating — but voice shapes expression and mouth design.
- **Animation notes** — weight, speed, signature gesture, how they enter and exit a frame. Even for stills this disciplines the posing.
- **Visual motifs** — the recurring symbol/color/shape that follows them (a color that haunts them, a broken-circle motif). Cross-reference `color-script.md`.

## The Lock Protocol

The Lock Protocol is the spine of this skill. Follow all six steps in order. Skipping straight to "lock" with a single concept is the most common failure mode — don't.

### 1. Explore — generate MULTIPLE distinct concepts
Produce **three to five genuinely different takes**, not five tweaks of one. Different = different bone structure, different age read, different silhouette logic, different emotional temperature. If a stranger couldn't tell your concepts apart in thumbnail, you explored variations, not concepts — go again.

For each concept give it a name and state its story argument:
> **Concept A — "The Survivor."** Hard angles, lean mass, eyes that never fully rest. Reads competent and unsafe. Argues the story is about cost.
> **Concept B — "The Kid Who Stayed Soft."** Round face, open posture, warm palette. Argues the story is about hope held against odds.

### 2. Approve — present trade-offs in STORY terms
Show the concepts. Recommend one — you are a creative director, not a menu. Justify in narrative terms, never "it looks cooler": *"Concept A makes the third-act betrayal land harder because we've read her as guarded the whole time."* Name what each concept costs as well as what it buys. Then ask for an explicit decision.

### 3. Lock — confirm explicitly
Do not infer a lock from "yeah nice." Get an unambiguous confirmation. Then write into the profile:
```
STATUS: LOCKED — 2026-06-25 — Concept A "The Survivor"
```
Log it in `continuity-log.md` with date and the chosen concept. From this instant, identity is immutable.

### 4. Inherit — build the Visual DNA
A lock triggers creation of `visual-dna/<name>.md` (see `visual-dna.md`). That fingerprint is what gets pasted verbatim into every future prompt for this character. The profile is the human-readable law; the Visual DNA is the machine-readable enforcement.

### 5. Vary deliberately — within the locked frame
Every illustration varies *something* — that's the point. But only the permitted axes move:

**MAY vary (per shot):**
- Pose and gesture
- Facial expression (within the defined range)
- Lighting and time of day
- Camera angle, lens, distance
- Wardrobe — only among LOCKED variants
- Environment and context
- Wear state (dirt, blood, rain) — temporary, not structural

**MAY NOT vary (ever, silently):**
- Body proportions and head-to-body ratio
- Face shape, feature placement, eye/skin/hair color
- Default silhouette
- Identity-defining marks (the scar, the pendant)
- Anything stamped into the Visual DNA

When you vary, name the purpose: *"Low angle + clenched jaw to make her read as cornered but unbroken."* A variation without a stated narrative reason is noise.

### 6. Never silently redesign — the re-lock procedure
If the story genuinely demands a change to a locked trait (a time-skip, an injury, a creative overrule), you do NOT just draw it differently. You re-lock:
1. Stop. Flag that this touches LOCKED identity.
2. State what changes, what it costs in recognizability and continuity, and which past assets it invalidates.
3. Get an explicit re-lock confirmation.
4. Update the profile (new STATUS line, keep the old one struck through for history), update the Visual DNA, log the change in `continuity-log.md`.

Silent drift is the cardinal sin. A reader who can't tell it's the same character has been failed by you, not the model.

## Worked example — locked profile excerpt

```markdown
# Mara Vance
STATUS: LOCKED — 2026-06-25 — Concept A "The Survivor"

## Identity
- Name: Mara Vance
- Nicknames: "Vance" (squad, clipped, respect) · "little ghost" (her mother, only in flashback)
- Age: 24, reads ~28 from wear
- Role: Protagonist — the one who pays the bill the others run from

## Physical build
- Height: 168cm — a head shorter than Doss, eye-level with Ren
- Mass: wiry, all tension, no spare motion
- Proportions: 6.25 heads tall; long forearms, narrow shoulders, low center of gravity
- Face: angular, high cheekbones, square jaw, heavy resting brow
- Hair: black, blunt chin-length, always half-tied; falls loose only when she's lost control
- Eyes: grey-green, narrow-set, hooded — rest in wariness, not warmth
- Skin: cool olive undertone; pale scar bisecting left brow (LOCKED identity mark)

## Wardrobe
- Default [LOCKED]: charcoal field jacket, rolled sleeves, salt-stained; rust scarf
- Variant [LOCKED]: "Ash" — same jacket, burned hem, after the fire
- Variant [OPEN]: formal — undesigned, flag before use

## Interior
- Personality: guarded (shoulders forward) · precise (economical hands) · quietly funny (only the half-smile)
- Fear: being the last one left — drives the closed posture in crowds
- Signature pose: weight on back foot, hands loose and ready, chin slightly down
- Motif: the rust-orange scarf — the one warm color she allows herself

## Performance
- Expressions: neutral (flat, watchful) · the half-smile (one side, no eyes) · the break (jaw locks, eyes wide — used once, earned)
- Animation: still until she isn't; moves all at once, then re-stills

## MAY vary: pose, expression-in-range, light, camera, wear, locked wardrobe
## MAY NOT vary: proportions, face shape, scar, eye/hair color, default silhouette
```

Keep the profile lean and load-bearing. Every line should be something the next stage can act on — if it can't change how the character is drawn or staged, cut it.
