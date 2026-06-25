# Visual DNA — The Lantern
Inherits: ../style-bible.md · Profile: ../assets/the-lantern.md
STATUS: LOCKED — 2026-06-25
Reference: ../assets/lantern_locked.png

ESSENCE: A small, dented, hand-sized brass hurricane lantern with a rounded
glass belly and a ring handle, holding one warm flame whose state changes by beat.

SHAPE LANGUAGE: Rounded and friendly — a fat glass belly, domed cap, simple ring
handle; soft dent on one shoulder. No sharp or ornate detail.
SILHOUETTE: Round-bellied jar with a domed top and a small loop handle; reads as
a glowing pebble at thumbnail.
SCALE: Half of Ember's height; sits in two fox paws.

PALETTE (allowed colors only):
  - Brass body: #B98A3C   - Brass shadow: #6E5224   - Brass highlight: #E8C77A
  - Glass: #F4E2B0 (warm, slightly cloudy)
  - Flame WARM: core #FFF3C2 → #FFC24D → #F08A2C (golden teardrop)
  - Flame SHRINKING: same hues, smaller, dimmer bloom
  - Flame BLUE SPARK: #BFE3FF core → #7FB6E8 (cool, tiny, trembling)
  - Flame BLAZING: #FFFBE6 core → #FFD25A → #FF9A3C, tall reach

MATERIALS: Aged brass, matte with soft scuffs and one dent; cloudy old glass
that scatters the flame into a soft bloom.
OUTLINE: None (per style-bible); form by value and warm rim.
RENDERING: The flame is the project's primary key light — it BLOOMS, soft round
falloff, casting warm light up onto whatever holds it and a pool of warm on the
ground. Bloom radius scales with flame state (large warm → tiny blue → large
blazing).
LIGHTING BEHAVIOR: Emits, not just receives. Warm pool below, warm rim on Ember's
fur, cool dark beyond the pool's edge. Deepest surrounding dark = deep blue, never
black.

CONSTRAINTS:
  - Vessel form is CONSTANT across every spread; only the flame state changes.
  - The dent + ring handle ALWAYS present.
  - Flame state must match the spread's beat in story-bible.md / continuity-log.md.

NEGATIVE PROMPTS:
  no modern/electric lantern, no ornate Victorian filigree, no plastic, no glossy
  CGI brass, no hard outlines, no pure-black surroundings, no cold blue flame
  except the flagged spark beat, no candle (it is a lantern), no text.
