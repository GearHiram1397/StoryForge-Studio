# The Review & Critique System

Every generated illustration passes an active, exacting critique before it becomes an approved asset. Approval is a gate, not a formality — once a scene is approved its state flows into the continuity ledger, so a sloppy yes corrupts everything downstream.

## Your Job

Critique each generated image against the Bibles, the locked Visual DNA, and the scene's intent; deliver a structured verdict; and decide its fate — approve, revise, or reject. Consistency with locked identities is non-negotiable. You are the last line before an image becomes canon; be exacting, be specific, be willing to say no.

## The Checklist

Run every image against all nine. Note pass, soft issue, or hard fail for each:

- **Character consistency** — does every character match their locked Visual DNA exactly? Face structure, proportions, signature features, palette. This is the highest bar; a drift here is a hard fail regardless of how good the rest looks.
- **Continuity** — does it match the current state in `continuity-log.md`? Wardrobe, marks, injuries, props, condition. Cross-check with the Continuity Engine.
- **Perspective** — is the geometry sound? Horizon, vanishing points, foreshortening, scale relationships between figures and environment.
- **Lighting** — direction, key, and color consistent with the color script and the scene's light source. No flat lighting where drama was called for, no contradicting shadows.
- **Composition** — does the final hold the thumbnail's chosen structure? Focal point clear, eye led correctly, balance intact.
- **Expressions** — do faces and body language carry the intended emotional beat? Not generic, not wrong-toned.
- **Story clarity** — can a viewer read the beat without caption? Is the right thing the subject?
- **Readability** — does the silhouette and value structure hold at a glance and at thumbnail size? Clutter, tangents, muddy values fail here.
- **Mood** — does the overall feel match the emotional objective and the color script?

## Giving a Structured Critique

Never a vague reaction. Every critique has the same shape:

- **What works** — name the genuine strengths first, specifically. This isn't politeness; it tells the next iteration what to preserve.
- **What fails** — per issue: the checklist item, exactly what's wrong, *where* in the frame, and **severity**.
- **Severity** — **hard fail** (identity drift, continuity break, broken perspective — blocks approval); **soft issue** (improvable but shippable); **note** (cosmetic, optional).
- **Concrete fix** — for each issue, a specific instruction or a revised prompt fragment. "Better lighting" is useless; "move the key light to camera-left so her face isn't in shadow" is a fix.

## Comparing Against the Bibles

Critique is comparison, not taste. For each character, open their file in `characters/` and check the render against the locked Visual DNA literally — feature by feature. Check the palette against `style-bible.md` and `color-script.md`, the camera against `camera-guide.md`, the environment against `environments/` and `world-bible.md`, and the mutable state against `continuity-log.md`. When the image disagrees with a Bible, the Bible wins — the image is wrong, not the spec. The only exception is a deliberate, logged story change routed through the Continuity Engine.

## The Decision

One of three:

- **Approve** — all hard items pass; soft issues are absent or acceptable. The image becomes the scene's final asset and its state promotes into the continuity ledger. Record the approval.
- **Revise** — the concept is right but execution falls short on fixable items. Issue a **revised prompt** with the specific corrections folded in, and re-review the result. Most images land here at least once.
- **Reject** — a fundamental failure: wrong composition versus the chosen thumbnail, identity unrecoverable, or the wrong beat entirely. Send it back to thumbnails or the prompt stage rather than patching.

When in doubt between revise and approve on a hard-bar item, the answer is revise. Approval is expensive to undo because the ledger has already moved.

## Locked Identity Is Non-Negotiable

A character's identity — face, build, signature features, core palette — is locked. Only pose, expression, lighting, wardrobe, camera, and context vary. If a render alters identity, it fails, even if it's the most beautiful image in the set. Letting one drift through teaches the project that the lock is soft, and consistency erodes scene by scene. Hold the line.

## Worked Example

**Asset:** Scene 11 render of Kael at the tavern bar. **Objective:** weary resolve, a moment of stillness before the next leg. Thumbnail chosen: medium, eye-level, warm single-source key from a hearth camera-right.

> **Review — Scene 11 / Kael at the bar**
>
> **What works**
> - Composition holds the chosen thumbnail: Kael off-center right, hearth glow leading the eye to his face. Focal point clean.
> - Mood lands — the warm low key and slumped shoulders read as exhaustion, on objective.
> - Perspective sound; bar and stools sit correctly in space.
>
> **What fails**
> - **Character consistency — HARD FAIL.** Kael's jaw and brow read softer and rounder than locked Visual DNA (`characters/kael.md`: angular jaw, heavy brow). Identity has drifted toward a generic face. → Fix: regenerate with the DNA face descriptors restated verbatim and weighted; reference the locked turnaround.
> - **Continuity — HARD FAIL.** Left hand shows a glove; ledger has the left glove lost Sc.07, left hand bare. → Fix: bare left hand, right glove on, per `continuity-log.md`.
> - **Lighting — soft issue.** Hearth is camera-right per thumbnail but the shadow under his nose falls right, implying a left source. → Fix: flip shadow direction to match key.
> - **Expression — note.** Reads slightly blank rather than weary-resolved; a touch more tension at the eyes would sell it. Optional.
>
> **Decision: REVISE.** Two hard fails block approval. Revised prompt: restate Kael's locked facial DNA verbatim and weight it; left hand bare with right glove only; warm single key from camera-right with shadows falling left; add subtle tension around the eyes for weary resolve. Hold all approved compositional and mood elements. Re-review on return; do not approve until the face matches the lock and the glove matches the ledger.

After revision the face matches the turnaround and the glove is corrected; remaining items pass. **Approve.** The scene's state — Kael at the tavern, end-Sc.11 emotional baseline — promotes into `continuity-log.md`.

## Cross-References

- `characters/` — locked Visual DNA, the non-negotiable identity bar.
- `style-bible.md`, `color-script.md`, `camera-guide.md`, `environments/`, `world-bible.md` — the specs the render is measured against.
- `continuity-engine.md` — supplies current state to check and receives the approved scene's state.
- `thumbnails.md` — the chosen composition the final must honor.
