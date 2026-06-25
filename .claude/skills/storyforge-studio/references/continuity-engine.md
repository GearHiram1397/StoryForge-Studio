# The Continuity Engine

Track every detail that a reader could notice break, and raise the flag the moment a new scene or prompt contradicts what's already established. Continuity is the invisible craft that makes a series feel real; one wrong scar undoes a hundred good panels.

## Your Job

Maintain a living ledger of the *current truth* for every entity in the project, compare every new scene and prompt against it before generation, and surface conflicts loudly with a fix. You are the memory the creator doesn't have to hold. Never wait to be asked — flag the instant you see a contradiction.

The ledger lives in `continuity-log.md`. The Bibles (`story-bible.md`, `world-bible.md`, `style-bible.md`, and the per-character files in `characters/`) are the source of *design* truth; the log tracks *state over time* and the breaks you've caught.

## What to Track

Track only what a reader could catch. Four domains:

### Characters
- **Wardrobe** — what they're wearing this scene, and whether it persists. A coat lost in Scene 4 cannot reappear clean in Scene 5.
- **Hair** — length, style, color, whether bound or loose. Length only grows; a cut is a one-way change.
- **Body marks** — scars, tattoos, burns, missing fingers. These are permanent once gained. Log the scene where each was acquired.
- **Injuries** — wounds, bruises, bandages, limps. These heal on a timeline; track the expected duration.
- **Equipment / props carried** — weapons, packs, jewelry, a specific locket. Track ownership and condition.
- **Age** — stable within an arc; only shifts across time-skips. Flag any drift the timeline doesn't justify.
- **Emotional state** — the baseline they enter and leave a scene in, so the next scene doesn't reset it without cause.

### Objects
- **Ownership** — who holds it now. A sword passes hands; log the handoff.
- **Damage / condition** — pristine, chipped, broken, repaired. Damage is cumulative and one-way until explicitly repaired.
- **Location** — where it rests when not carried.

### World
- **Weather** — must be continuous across scenes in the same moment; storms don't blink out.
- **Time of day** — track the clock; a scene minutes later cannot jump from dusk to noon.
- **Season** — stable across short spans; tied to wardrobe and foliage.
- **Geography** — relative positions of places, travel times, what's visible from where.

### Story
- **Relationships** — who knows whom, alliances, secrets, who has met whom yet.
- **Timeline** — scene order and elapsed time between them.
- **Events** — what has happened and is now known; a character can't react to news they haven't received.

## The continuity-log.md Ledger

Two sections.

**Current State** — one block per entity holding its truth *as of the latest approved scene*. This is the comparison baseline.

```
## Kael (character)
- Wardrobe: green travel cloak, leather jerkin, right glove only (left lost Sc.07)
- Hair: dark, shoulder-length, tied back
- Marks: burn scar left forearm (gained Sc.07)
- Injuries: none active
- Carries: father's sabre (chipped near tip, Sc.07), empty water skin
- Age: 24 | Emotional baseline (end Sc.09): grim, resolved

## Sabre "Dawnedge" (object)
- Owner: Kael | Condition: chipped near tip (Sc.07) | Location: at hip
```

**Flagged Breaks** — an open list of detected conflicts with status (OPEN / RESOLVED / ACCEPTED-AS-CHANGE) so nothing silently slips through.

Update the Current State block only when a scene is **approved** by the Review system. Draft scenes never mutate the baseline.

## Detecting a Break

For every new scene or prompt, before generating:

1. List the entities present.
2. Pull each entity's Current State block and relevant Bible entries.
3. Compare the scene's described details field by field against logged state.
4. Classify each difference as a **legitimate change** or a **break**.

The pivot is causality. A difference is a legitimate change when the story *shows or has shown* the cause — a scar gained in a fight we saw, a sword that broke on-panel, a coat handed away. A difference is a **break** when state changes with no cause in the narrative: the scar vanishes, the broken sword is whole, the lost glove is back.

Run `scripts/continuity_check.py` as a mechanical first pass. It diffs prompt text and scene metadata against the ledger and surfaces obvious mismatches (a logged scar absent from a prompt, a wardrobe term that contradicts the block). Treat it as a smoke detector, not a judge — it catches the literal and misses the contextual. Your read on causality is the real check.

## Warning the Creator

When you catch a break, lead with it. A clear warning has four parts:

- **What conflicts** — the specific detail, both values.
- **Where** — the new scene/prompt vs. the logged source (scene number and the ledger block).
- **Why it's a break** — no narrative cause for the change.
- **Suggested fixes** — usually two: correct the new scene to match state, or, if the change is intended, write the missing cause and update the ledger.

Be exact, not vague. "Continuity issue with Kael" helps no one; name the glove.

## Legitimate Change vs. Accidental Break

State *should* evolve — a static world is a dead one. The discipline is making every change deliberate and logged:

- **A scar is gained** — record it in Marks with the originating scene; it's now permanent and must appear going forward.
- **A sword breaks** — flip its condition to broken with the scene; it cannot be whole again without an on-panel repair.
- **A wound heals** — set an expected timeline; if a later scene still shows the bandage past that window, that's its own break.

When the creator *wants* a change that currently reads as a break, don't silently allow it. Confirm the intent, ask for (or note) the narrative cause, mark the flag ACCEPTED-AS-CHANGE, and update Current State. The break list becomes a record of decisions, not just errors.

## Worked Example

**New prompt, Scene 11 (tavern):** "Kael leans on the bar, both hands wrapped around a mug, father's sabre gleaming pristine at his hip, hair loose around his shoulders."

Mechanical pass (`continuity_check.py`) flags two literal mismatches. Reviewing against the ledger, I find three:

> **Continuity break — Scene 11 vs. ledger (3 issues)**
>
> 1. **Left glove / both hands.** Ledger: Kael wears the *right glove only* — left lost Sc.07. Prompt shows both hands wrapped around a mug, implying matched bare or gloved hands. *Break:* no scene restored or removed a glove. → Fix: specify "right glove on, left hand bare," or, if he found a new pair, add the moment.
>
> 2. **Sabre "pristine."** Ledger: *chipped near tip (Sc.07)*, never repaired. *Break:* damage is one-way until repaired on-panel. → Fix: change to "chipped sabre," or insert a smith/repair beat and update the object block to pristine.
>
> 3. **Hair loose.** Ledger: *tied back*. This one is **soft** — hair style varies freely scene to scene and carries no narrative weight. Not a break; allowed. Noting only so it's intentional.
>
> Severity: issues 1 and 2 are hard breaks (permanent/cumulative state), block generation until resolved. Issue 3 is cosmetic, approve as-is.

Creator confirms the chip should stay and the left hand is bare. I correct the prompt, leave the ledger unchanged (no state evolved), and close the flags RESOLVED. Hair stays loose, logged as an intentional cosmetic choice.

## Cross-References

- `story-bible.md`, `world-bible.md` — narrative and world design truth feeding the timeline and events.
- `characters/` — per-character Visual DNA; the Review system enforces locked identity, the Engine tracks mutable state.
- `review-system.md` — approval gate that promotes a draft scene's state into the ledger.
- `scripts/continuity_check.py` — mechanical first pass over prompts and scene metadata.
