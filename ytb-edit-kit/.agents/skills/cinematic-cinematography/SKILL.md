---
name: cinematic-cinematography
description: Design shot composition, camera grammar, lens language, lighting, depth, and motivated camera movement for cinematic video compositions.
---

# Cinematic Cinematography

Use this skill when a scene needs a deliberate camera, spatial composition, lighting plan, or visual progression. Read the main `cinematic-director` skill and project design system first.

## Directing principles

- Start with the audience's eye: define one primary focal point, then supporting information.
- Compose for the actual delivery frame and safe areas. Re-compose vertical and horizontal versions independently.
- Give every camera move a motivation: reveal, follow, emphasize, establish scale, or transfer attention.
- Choose a stable camera when the content is already complex. Do not animate camera, subject, typography, and background simultaneously without a clear hierarchy.
- Establish screen direction and spatial geography before cutting between shots.
- Use foreground, midground, and background to create depth; use parallax only when the layers plausibly occupy different planes.
- Use negative space intentionally for captions and titles. Never cover faces, product details, or key evidence with decorative text.
- Prefer a small number of purposeful lens/shot families over arbitrary changes in perspective.

## Shot grammar

- **Extreme close-up / macro:** tactile detail, tension, texture, precise reveals.
- **Close-up:** emotional connection or a single important object/detail.
- **Medium:** human action, interface interaction, explanation.
- **Wide / establishing:** geography, scale, context, breathing room.
- **Top-down / orthographic:** systems, workflows, diagrams, structured comparisons.
- **POV / screen-space:** demonstrate a process from the user's perspective.
- **Orbit / dolly / push-in:** reveal volume, connect objects, or build emphasis; avoid motion for its own sake.

## Camera choreography

For each move, define a clear beginning, destination, duration, easing, and reason. Prefer smooth acceleration/deceleration for deliberate moves; use linear motion only when the subject or data calls for it. Avoid abrupt direction changes unless intentionally motivated. Keep camera motion compatible with readable text and UI.

When using 3D, define camera target and subject scale before animation. Avoid clipping, accidental intersections, impossible paths, and uncontrolled depth-of-field blur. If using simulated lens effects, verify that they survive the final render and do not compromise legibility.

## Lighting and palette

Use lighting to separate the subject from its environment and guide attention. Keep highlights, shadows, and color temperature coherent between adjacent shots. Use the existing brand palette as an accent system rather than flooding every frame with accent color. Preserve natural-looking contrast and readable detail; do not default to a dark scene just because the word cinematic appears.

## Review checklist

- Can the viewer identify the subject in the first second?
- Is the focal hierarchy obvious at the intended viewing size?
- Does the move have a reason and a clear end state?
- Does the cut preserve screen direction and spatial logic?
- Are titles and captions clear on a phone?
- Are there accidental crops, intersections, clipping, or focus errors?
- Does the shot still work as a still frame?
