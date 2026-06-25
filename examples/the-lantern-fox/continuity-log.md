# Continuity Log — The Lantern Fox

Living ledger of what is true *right now*, plus any flagged contradictions. The
lantern's flame state is the highest-risk continuity element (it legitimately
changes by beat), so it is tracked explicitly here.

## Current State by Entity

### Characters
- **Ember:** LOCKED. Russet+cream kit, flame-shaped cream chest blaze, white
  tail tip, big ears/eyes, amber eyes. Carries the lantern. Emotional state moves
  cozy → brave → dread → joy → peace across the night. Identity never changes.

### Objects / Assets
- **The Lantern:** LOCKED vessel (dented brass hurricane lantern, ring handle).
  Owner: Ember. **Flame state by spread (must match):**
  - Spreads 1, 4, 5, 14 → WARM (golden teardrop)
  - Spreads 6–8 → SHRINKING (smaller, after sharing light)
  - Spreads 9–10 → BLUE SPARK (the turn — single cool spark)
  - Spreads 12–13 → BLAZING (tall, lighting the first star)

### World
- **Sky state:** dark (stars out) from spread 3 until spread 13, when it
  relights gold. **Rule:** no star visible in spreads 3–12; do not let a render
  sneak stars into the sky before the relight.
- **Time:** one continuous night, dusk → pre-dawn; strictly forward.
- **Lantern Path terrain:** constant pale stones / tree shapes / ridge marker;
  only light changes by beat.

### Story
- **Plot state:** journey structure locked; turn at spread 9, climax at 13.

---

## Flagged Breaks
_Severity: LOW | MEDIUM | HIGH. Status: OPEN | RESOLVED | WONTFIX._

| ID | Where | What Conflicts | Severity | Status | Resolution |
|---|---|---|---|---|---|
| C-001 | (watch) any spread 3–12 | stars appearing before the relight | HIGH | OPEN | add "no stars in sky" to negatives for these spreads |
| C-002 | (watch) spreads 9–10 | flame rendered warm/gold instead of blue spark | HIGH | OPEN | enforce BLUE SPARK state in prompt slot 2 |

_(C-001/C-002 are pre-emptive watch items, not errors yet — the continuity
engine pre-loads the known failure modes so prompts exclude them up front.)_
