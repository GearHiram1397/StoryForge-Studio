# Environment Bible

Build and maintain a permanent library of every location your story visits, so the same tavern, the same forest clearing, the same throne room renders as the *same place* every time it appears. One file per location in `environments/<location>.md`.

## Why locations get libraries

A story returns to its places. If the protagonist's bedroom drifts — different window, different wood tone, different light — every panel quietly lies to the reader. Locations are characters that don't move. Treat them with the same rigor: design once, lock, reuse.

You are not decorating panels. You are building a stable world that the Illustration Plan can draw from blind, knowing each call to a location yields continuity.

## Inherit before you invent

Never design a location in a vacuum. Pull from the canon already established:

- **World Bible** — gives you the region, its history, its technology level, its social texture. A dock tavern in a smuggler's port is not a dock tavern in a temple city. Geography, era, and culture constrain architecture and materials.
- **Style Bible** — gives you the rendering language: line weight, palette discipline, level of detail, how light is handled. Every location obeys it.
- **Color Script** — tells you the emotional color arc of the chapter the location appears in. A location's *base* palette is fixed, but its lit appearance bends to the scene's emotional key.

If a location contradicts the World Bible, the World Bible wins. Fix the location.

## Categories

Organize the library by type; each type has recurring concerns to nail down. Use these as a checklist, not a cage.

- **Forests** — canopy density, light penetration, undergrowth, path or no path, age of trees, ambient life.
- **Cities** — scale, density, verticality, wealth gradient between districts, signage, crowd, sky visibility.
- **Interiors** — room function, clutter vs. order, ceiling height, light sources, what the walls say about the owner.
- **Mountains** — altitude cues, exposure, rock type, snow line, treacherousness, scale against figures.
- **Oceans / coasts** — water color and mood, horizon, vessels, shore material, weather volatility.
- **Castles / fortresses** — defensive logic, grandeur vs. decay, ceremonial vs. functional spaces.
- **Dungeons / caves** — confinement, light source (always name it), damp, threat, what built it.
- **Schools** — institutional texture, age of students, worn vs. polished, the gap between official and lived-in.
- **Shops** — what's sold (drives every prop), counter, light, density of goods, smell.
- **Streets** — width, surface, traffic, the buildings that wall it, time-of-day rhythm.
- **Villages** — vernacular architecture, central gathering point, livelihood, isolation.
- **Ruins** — what it was, what destroyed it, how nature reclaims it, danger.
- **Temples** — the faith it serves, scale meant to humble, ritual objects, light as the divine.

## What every entry records

A location entry is a specification dense enough that an illustrator who has never seen the place can render it on-model. Capture all of:

- **Mood** — the single dominant feeling. The north star for every other choice.
- **Architecture / form** — structure, scale, layout, proportions, vernacular style.
- **Materials** — stone, timber, plaster, metal, fabric; their condition, age, and finish.
- **Lighting** — sources, direction, quality (hard/soft), default key. Lighting *makes* a location.
- **Color palette** — the fixed base palette (3-5 anchor colors) the place owns regardless of scene.
- **Time of day** — the canonical or most-seen time; note how the place changes across the clock.
- **Weather** — default conditions and how the place reads in rain, fog, snow.
- **Sounds** — ambient audio. Informs mood and what's happening off-panel.
- **Smells** — sensory grounding; often drives a detail (smoke, salt, rot, incense).
- **Visual motifs** — the 2-3 recurring signature elements that make this place instantly recognizable. The continuity anchors.
- **Camera recommendations** — the shots that serve this space best; the establishing angle; sightlines to exploit.
- **Inheritance notes** — which World Bible region and Style Bible rules this draws from.
- **Variants** — sanctioned alternate states (day/night, before/after a fire, seasonal).

## Visual motifs are the continuity anchors

Most of a location can flex. The motifs cannot. Pick the few elements that *define recognition* — the crooked chimney, the green-glass bottle wall behind the bar, the water stain shaped like a wolf — and treat them as immutable. When a location reappears, these must be present and identical. They are how the reader knows "we're back."

Name 2-3. No more, or nothing is special. No fewer, or the place has no fingerprint.

## Locking a location

A location locks like a character. Once its design is approved:

- **Identity is immutable** — architecture, materials, base palette, and signature motifs are frozen. They do not redesign between appearances.
- **Only context varies** — lighting key, time of day, weather, camera angle, who's present, and the state of action. The tavern can be sunlit-empty or candlelit-brawling; it is the same tavern.
- Mark the entry `STATUS: LOCKED` with a date. Log the lock in `continuity-log.md`.
- After lock, generate a small set of canonical reference views (establishing wide, a key interior angle, a signature-detail close) into `visual-dna/` if the location is signature/recurring. These become the visual ground truth.
- Changing a locked location requires an explicit re-lock and a continuity-log entry explaining the diegetic reason (the fire, the renovation, the siege).

## Worked example

`environments/the-salt-wolf-tavern.md`

```
# The Salt Wolf Tavern
STATUS: LOCKED (2026-03-14)
Inherits: World Bible — Harrowmouth dock district; Style Bible v2 (warm-grit palette, heavy line)

MOOD
Worn refuge. Loud, low-ceilinged, defiantly warm against the cold port outside.

ARCHITECTURE / FORM
Single long room, timber-framed, sagging center beam. Bar runs the left wall.
Low ceiling (figures nearly touch it). Mezzanine of three private booths at rear,
reached by a ladder-steep stair. Door faces the harbor; salt warps it shut.

MATERIALS
Black oak, smoke-darkened. Brass fittings gone green. Tin tankards.
Floor: planks worn pale in the traffic lanes, sticky everywhere else.

LIGHTING
Default key: low, amber, from below — fire in the hearth + table candles.
Light pools at the bar and tables; corners stay in protective shadow.
Daytime: one grimy window throws a single cold shaft across the smoke.

COLOR PALETTE (base, fixed)
Smoke-black, ember-amber, brass-green, tankard-tin, one note of dried-blood red
(the door, the bar rag).

TIME OF DAY
Canonical: night. Always feels like night even at noon — the place eats daylight.

WEATHER
Reads best with weather pressing in from outside: rain streaking the window,
fog at the door. Interior never changes; the threshold does.

SOUNDS
Low roar of talk, a cracked fiddle, the harbor bell, the warped door fighting its frame.

SMELLS
Spilled ale, woodsmoke, wet wool, salt, old fish under it all.

VISUAL MOTIFS (immutable — these ARE the tavern)
1. The wolf-skull nailed over the hearth, jaw wired open.
2. The wall of green-glass bottles behind the bar, lit from behind.
3. The sagging center beam, carved with a hundred initials.

CAMERA
Establish: low wide from the doorway, beam leading the eye to the lit bar.
Intimacy: tight two-shots in the rear booths, candle as key.
Avoid: high overheads — they flatten the oppressive low ceiling that sells the mood.

VARIANTS
- Empty/dawn: cold window-shaft, chairs up, motifs still present.
- After the brawl (ch.12): overturned tables, one bottle wall smashed — RE-LOCK pending.
```

Cross-reference: pair every locked location with the characters who own or haunt it in `continuity-engine`, and feed its camera notes up to `camera-guide.md`.
