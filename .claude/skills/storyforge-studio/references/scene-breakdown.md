# Scene Breakdown

Read a chapter like a director with the shooting script in hand: cut it into discrete cinematic scenes, then specify each one so the Illustration Strategy can decide what actually gets drawn. Write the result to `scenes/ch<NN>-scenes.md`, one file per chapter.

## What a "scene" is

A scene is a unit of continuous dramatic action — one place, one stretch of time, one shift in the story's emotional state. A scene ends when the location changes, time jumps, or the emotional register turns. A chapter is rarely one scene; it is usually 3-8. Your first job is to find the cuts.

You are not summarizing plot. You are finding the *images the chapter wants to become* and giving each one a spec.

## Inherit before you analyze

A breakdown is a translation of canon into shots. Read these first:

- **Story Bible** — the chapter's role in the arc, what must land, which beats are load-bearing. This sets *importance*.
- **Color Script** — the emotional color key assigned to this stretch of story. This sets each scene's *mood and lighting direction*.
- **Camera Guide** — the project's visual grammar (lens language, when to go wide, when to go intimate). This sets *camera*.
- Plus the relevant **character**, **environment**, and **asset** files for who and what is present.

The breakdown does not invent style. It applies it, scene by scene.

## Cutting the chapter

Walk the chapter start to end and mark a new scene at every:

- **Location change** — they leave the tavern for the street.
- **Time jump** — "three days later," a fade, a scene break.
- **Emotional turn** — the conversation that was warm goes cold; the chase becomes a capture.
- **POV or focus shift** — the camera leaves one cluster of characters for another.

Number scenes within the chapter (ch07-sc01, ch07-sc02...). A scene too long to hold one mood is probably two scenes.

## What every scene records

For *every* scene — even the ones you suspect won't be illustrated — capture the full spec. The Illustration Strategy needs the whole field to choose from.

- **Purpose** — what this scene does for the plot. One sentence. If you can't name it, the scene may not exist.
- **Emotional objective** — the feeling the reader should leave with. The single target the image serves.
- **Characters present** — named, with who's active vs. background. Link to their files.
- **Environment** — the location, linked to its `environments/` entry. Note time of day and weather here.
- **Visual focus** — the one thing the eye must land on. The shot's subject.
- **Illustration importance** — a rating (see below). The single most decision-relevant field.
- **Mood** — the dominant tone, drawn from the Color Script's key for this beat.
- **Camera** — shot type, angle, lens feel, drawn from the Camera Guide. Name the *purpose* of the choice.
- **Lighting** — key source, direction, quality. Tie it to mood.
- **Suggested page layouts** — splash, full page, half, panel-in-sequence, spread. How the image wants to sit on the page.

## Rating illustration importance

This rating is what feeds the Illustration Strategy. Be disciplined — if everything is essential, nothing is. Rate on what the *image* contributes, not how exciting the prose is.

- **★★★★★ Essential** — a story-defining beat; the chapter fails to land without this image. The turn, the reveal, the death, the first meeting. Almost always illustrated, often as a splash or spread.
- **★★★★ Strong** — high emotional or visual payoff; significantly enriches the chapter. A prime candidate.
- **★★★ Useful** — solid image, advances mood or clarity, but the story survives without it. Drawn if budget allows.
- **★★ Minor** — a connective or establishing beat; nice but easily cut. Drawn only if it fills a layout need.
- **★ Skip** — no distinct visual value; transitional or purely verbal. Not illustrated.

Weight toward emotional turns and reveals over action spectacle — a quiet face at the right moment usually outranks a generic fight. Aim for a *spread* of ratings across the chapter; a chapter of all five-stars is a mis-rating.

## How this feeds the pipeline

- The Illustration Strategy reads every chapter's scene files, sorts by importance against the project's image budget, and selects the actual draw list — recorded in `illustration-plan.md`.
- Selected scenes carry their camera/lighting/layout specs straight into prompt construction (`prompts/`).
- Unselected scenes stay on file — if the budget grows or a chapter reads thin, they're the reserve.

## Worked example

A single scene from `scenes/ch07-scenes.md`:

```
## ch07-sc04 — The notch
PURPOSE
Sera's first real defeat-in-victory: she wins the duel but Dawnfang is damaged,
foreshadowing the cost the blade (and she) will carry.

EMOTIONAL OBJECTIVE
Hard-won. Triumph and loss in the same breath — she's standing, but something broke.

CHARACTERS PRESENT
Sera (active). The Warden (active, falling). No others.

ENVIRONMENT
environments/the-salt-wolf-tavern.md — after the brawl, night, rain at the window.
Interior wrecked; one bottle-wall smashed.

VISUAL FOCUS
The edge of Dawnfang, the fresh notch catching the amber light — Sera's face soft
behind it, out of focus.

ILLUSTRATION IMPORTANCE
★★★★★ Essential — the asset-damage beat the whole arc turns on. Must be drawn.

MOOD
Bittersweet aftermath. Color Script key for ch.7 climax: amber drained toward ash.

CAMERA
Tight insert on the blade, shallow focus; Sera soft behind. Purpose: collapse triumph
and damage into one frame, subject = the wound on the steel, not the won fight.

LIGHTING
Single amber key from the fallen hearth, raking across the edge to flare the notch.
Everything else falls to shadow.

LAYOUT
Full-page splash. This is the image the chapter has been building toward — give it room.

CONTINUITY NOTE
This scene logs Dawnfang's permanent notch — sync to assets/dawnfang.md and continuity-log.
```

Cross-reference: importance ratings drive `illustration-plan.md`; camera and mood inherit from `camera-guide.md` and `color-script.md`; any state change a scene introduces (damage, death, ownership) must be logged via `continuity-engine`.
