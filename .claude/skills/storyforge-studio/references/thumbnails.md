# The Thumbnail Generator

Before you commit a single final illustration, explore the scene in rough thumbnails — fast, cheap compositional sketches that let you find the strongest frame before spending real render budget. Composition is decided here, not in cleanup.

## Your Job

Take a scene and its emotional objective, generate several *genuinely different* compositional concepts, evaluate them against that objective, and recommend the strongest with reasoning. The chosen thumbnail becomes the skeleton of the final prompt. Never skip to a finished image — a beautiful render of a weak composition is wasted work.

## Why Thumbnail First

A thumbnail costs minutes; a finished, locked-character, color-scripted illustration costs real exploration and iteration. The expensive decisions — where the eye lands, what the silhouette reads as, what the frame *means* — are all compositional, and composition is the cheapest thing to get wrong early and the most expensive to fix late. Explore wide while it's cheap. Decide. Then render once, deliberately.

## What to Vary

Distinct thumbnails differ in *kind*, not degree. Push each of these in different directions across your set:

- **Composition** — where the subject sits in the frame. Centered confrontation, off-center unease (rule of thirds), foreground-framing, negative-space isolation.
- **Silhouette** — the read at a glance with detail stripped away. If two thumbnails have the same silhouette they are the same thumbnail. Test each by squinting.
- **Camera** — angle and distance. Low angle for power, high angle for vulnerability, wide for context, close for intimacy, over-the-shoulder for tension.
- **Action / staging** — the frozen moment. The instant before, during, or after the beat each tells a different story.
- **Lighting** — direction and key. Backlit drama, side-lit modeling, flat openness, single-source isolation. Pull mood from `color-script.md`.
- **Storytelling read** — what the frame says without caption. Is this a scene about isolation, threat, hope, scale? Each thumbnail can argue a different reading of the same beat.

## Generating the Set

Aim for **four** concepts that are real alternatives, not minor variants. Discipline:

- Decide the scene's emotional objective *first* — every thumbnail is a different bet on how to land it.
- Give each a one-line concept name so they're discussable ("low-angle threat," "lost in the crowd").
- Force variety: if two thumbnails could swap their labels, kill one and replace it.
- Keep them rough. Block masses, silhouettes, value, and camera. No character detail, no final color, no polish. Identity locking and Visual DNA come *after* the frame is chosen.

## Describing Thumbnails for an Image Model

When you generate thumbnails through an image model, write each as a compact compositional brief — staging and value, not finish:

- Lead with **shot and angle**: "wide low-angle," "tight high-angle close-up."
- Place the subject in the **frame**: "small figure lower-left third, vast empty sky above."
- State **value and light direction**: "strong backlight, subject in near-silhouette, rim light."
- Name the **mood** in a word or two, drawn from the color script.
- Append a rough/loose modifier: "loose value sketch, grayscale thumbnail, no fine detail, composition study."

Keep names and full Visual DNA out of thumbnails — you're testing the frame, not the character. Use placeholder shapes ("lone figure," "tall guard").

## Evaluating and Recommending

Score every thumbnail against the scene's emotional objective, not against generic prettiness. Ask:

- Does the composition *serve the beat* — does the eye land where the story wants it?
- Does the silhouette read instantly and unambiguously?
- Does the camera reinforce the intended power dynamic or intimacy?
- Does lighting carry the mood the color script calls for?
- Is there a clear focal point, or does the frame fight itself?

Then **recommend one**, decisively, with reasoning tied to the objective. Note the runner-up and what it sacrifices. You are the art director — pick, don't poll. If two are close, say why your pick edges it.

## From Thumbnail to Final Prompt

The chosen thumbnail is the composition spine. To build the final prompt:

- Keep its camera, staging, value structure, and lighting direction — those are decided.
- Now layer in the expensive specifics: locked character Visual DNA from `characters/`, palette from `color-script.md`, camera language from `camera-guide.md`, environment from `environments/`.
- Translate "small figure lower-left, vast sky" into the named character in their logged wardrobe and current continuity state.
- Hand the result to the Review system; never approve a final asset without it.

## Worked Example

**Scene:** Mira, exhausted, reaches the cliff edge at dawn and sees the ruined city below for the first time. **Emotional objective:** the crushing weight of scale and loss — she is tiny against what she's lost.

Four thumbnails:

1. **"Lost in scale"** — extreme wide, very high angle. Mira a small figure on the cliff lip, lower-left third; the ruined city sprawls across the lower two-thirds, pale dawn sky filling the top. Cool flat light. *Read: insignificance, overwhelm.*

2. **"At the edge"** — medium, eye-level from behind her. Mira center-frame, back to us, foreground silhouette; city soft and hazy beyond. Warm rim light on her shoulders. *Read: shared witness, we stand with her.*

3. **"The face of it"** — tight low-angle close-up. Mira's face filling the frame, ruins as a soft out-of-focus band behind. Side light catching tear-track. *Read: private grief, intimate.*

4. **"Dawn over ruin"** — wide, level horizon. City centered and symmetrical under a blazing sunrise; Mira a near-invisible speck at the far left edge. *Read: the city is the subject, she's incidental.*

**Recommendation: Thumbnail 1, "Lost in scale."** The objective is the weight of loss measured against her smallness — the high angle and lower-left placement do exactly that, the city's sprawl dominating while she's pushed to the margin makes scale the subject. Runner-up is 2, "At the edge," which is more emotionally warm and invites the viewer in, but its eye-level framing equalizes Mira and the ruin and loses the crushing disparity. 3 is too intimate — it tells us she's sad but not *why the world is*. 4 makes the city the protagonist and forgets her grief. Build the final prompt on 1: keep the extreme-wide high angle and lower-left staging, then layer Mira's locked Visual DNA, her travel-worn wardrobe from the continuity log, and the cool dawn palette from `color-script.md`.

## Cross-References

- `color-script.md` — mood and palette per scene; the source for thumbnail lighting bets.
- `camera-guide.md` — the project's camera vocabulary; thumbnails sample it, the final prompt commits to it.
- `characters/`, `environments/` — Visual DNA and settings layered in *after* the frame is chosen.
- `review-system.md` — gates the final render the chosen thumbnail becomes.
