# Asset Library

Build reusable libraries for the objects your story carries — weapons, armor, vehicles, artifacts, animals, props — so a recurring object stays the *same object* across every panel it appears in. One file per asset in `assets/<asset>.md`.

## When an object earns a library entry

Most things on a page are scenery and need no file. An asset earns an entry when continuity matters — when getting it wrong would break the story or the reader's trust. Give an entry to any object that is:

- **Recurring** — appears in more than one scene and must match itself.
- **Signature** — tied to a character or the plot's identity (the hero's sword, the cursed locket, the ship).
- **Plot-bearing** — its state, ownership, or location *is* a story beat (the key, the poison vial, the map).
- **Distinctive enough to be recognized** — readers are meant to clock "that's the same one."

A nameless background crate does not get a file. A crate the heist hinges on does. When in doubt, ask: if this rendered differently next chapter, would a careful reader notice or care? If yes, log it.

## Inherit before you invent

Assets do not float free of the world:

- **World Bible** — sets the technology level, materials available, craftsmanship, magic rules. A blade in a bronze-age culture cannot be folded steel.
- **Style Bible** — dictates how the object is rendered: detail level, line, palette discipline, ornamentation tolerance.
- **Owning character's Visual DNA** — a signature asset borrows the owner's palette and motifs so they read as belonging together.

If an asset contradicts the World Bible's rules (a flintlock in a swordless setting), the Bible wins.

## Categories

Each type drags in its own concerns. Use as a checklist.

- **Weapons** — reach, edge vs. blunt, wear, maker's marks, how it's carried.
- **Armor** — coverage, material, fit, ceremonial vs. battle, damage history.
- **Vehicles** — scale, propulsion, capacity, condition, interior vs. exterior.
- **Furniture** — function, craftsmanship, ownership, what it says about a room.
- **Plants** — botanical logic, signature flora, magical or mundane, seasonal state.
- **Food** — cultural origin, presentation, abundance vs. scarcity, what it signals.
- **Technology** — power source, era, interface, reliability, who can use it.
- **Magic artifacts** — power, cost, activation tell, visual signature when active vs. dormant.
- **Animals** — species, markings, temperament, recurring vs. crowd.
- **Monsters** — anatomy, scale, threat read, signature features (lock these hard).
- **Companions** — the named, recurring creature — treat like a character (full Visual DNA).
- **Books** — binding, age, contents, significance, who reads it.
- **Tools** — trade, wear from use, ownership.
- **Props** — anything a character handles that recurs (a pipe, a pocket watch, a flask).

## Fields to record

A useful asset entry is dense enough to render the object on-model from text alone:

- **Form** — shape, silhouette, proportions, the line that makes it recognizable.
- **Materials** — what it's made of, finish, and condition.
- **Scale** — size against a human figure. State it explicitly; scale errors are the most common asset failure.
- **Palette** — anchor colors. For signature assets, inherited from the owner's Visual DNA.
- **Function** — what it does and how it's used / held / worn / activated.
- **Ownership** — who has it now, and the chain of who held it before (plot-relevant for stolen, gifted, inherited objects).
- **Story significance** — why it matters. The narrative purpose. If it has none and isn't recurring, it shouldn't have a file.
- **Variants** — sanctioned alternate forms (sheathed/drawn, dormant/active, clean/bloodied).
- **State over time** — damage, wear, modification, and *when* each change happens. The asset's timeline.

## Signature assets get Visual DNA and a LOCK

A signature asset is treated like a character:

- Give it a **Visual DNA** entry in `visual-dna/` — canonical reference renders (hero view, detail, in-hand) that are the visual ground truth.
- Inherit the **owner's palette and motifs** so the object and its bearer read as a unit.
- **LOCK** the design once approved: form, materials, palette, and signature details are immutable.
- After lock, **only state varies** — sheathed vs. drawn, glowing vs. dark, pristine vs. damaged — never the core identity.
- Mark `STATUS: LOCKED` with a date; record the lock in `continuity-log.md`.

## Tracking ownership, damage, and location

Assets have lives. The library entry holds the *current* truth; the **continuity-engine** holds the *timeline*. Keep them in sync:

- **Ownership changes** — when an asset is taken, given, lost, or inherited, update the entry's Ownership field AND log the transfer in `continuity-log.md` with the scene reference.
- **Damage / state changes** — when an asset is chipped, broken, repaired, or transformed, append to its State-over-time timeline with the scene where it happened. After that scene, the asset renders in its new state — a sword nicked in ch.7 stays nicked in ch.8.
- **Location** — for plot-critical objects (the missing key), track where it physically is per scene. The continuity-log is the source of truth for "who has the X right now."

The rule: a state change is permanent forward in story time until another logged change reverses it. Never silently restore a damaged asset.

## Worked example

`assets/dawnfang.md`

```
# Dawnfang — Sera's sword
STATUS: LOCKED (2026-02-09)
Inherits: World Bible — Vael steelcraft; Visual DNA — Sera (cold-iron + dawn-gold palette)

FORM
Single-edged saber, gentle forward curve. Long fuller. The pommel is a closed
fist of gold; the guard, two swept gold quillons like spread wings.

MATERIALS
Pattern-welded steel, watered grain visible up the blade. Gold furniture.
Wire-wrapped grip, leather worn black at the bind.

SCALE
Blade ~80cm; full length to mid-thigh on Sera. Two-finger taller than her forearm.

PALETTE (inherited from Sera's Visual DNA)
Cold steel-grey, dawn-gold, the black of the worn grip. One ember glint at the edge
when it catches light.

FUNCTION
Drawn cross-body from a left-hip scabbard. Light, fast, made for the cut not the thrust.

OWNERSHIP
Current: Sera (ch.1–). Forged by her mother; inherited at the mother's death (backstory).
Chain matters: it is the only thing of her mother's she keeps.

STORY SIGNIFICANCE
Her inheritance and her resolve made physical. Its state mirrors hers.

VARIANTS
- Sheathed: only gold pommel and scabbard mouth show.
- Drawn, clean (ch.1–6).
- The notch (see timeline) — permanent forward.

STATE OVER TIME (timeline — keep synced with continuity-log)
- ch.7 sc.4: deep notch taken near the tip parrying the Warden's axe. PERMANENT.
  Renders nicked from here forward.
- ch.14: re-ground by the smith, notch honed to a shallow scar — still visible.
```

Cross-reference: ownership and damage events live in `continuity-engine`; signature renders live in `visual-dna/`; the owning character's file links back here.
