---
name: motion-graphics
description: Create frame-accurate motion graphics, typography, transitions, kinetic text, UI animation, and reusable animation systems in Remotion and HyperFrames.
---

# Motion Graphics

Build a coherent motion language tied to story, brand, and sound. Use frame-based deterministic animation for rendered video.

## Before animating
Define hierarchy, entry/hold/exit, duration, easing, overshoot, direction, rhythm, and the relationship to narration and sound. Establish a small reusable vocabulary rather than inventing a new transition for every shot.

## Remotion
- Use useCurrentFrame, interpolate, spring, Sequence, and shared project motion primitives.
- Derive every animated value from frame and explicit FPS/duration. Avoid wall-clock time, randomness without a fixed seed, and browser-only state.
- Keep animations within composition bounds and test first, middle, and last frames.
- Reuse src/CinematicMotion.jsx and src/brand.js. Do not reintroduce one-off brand colors or font families.
- Keep transform composition deliberate: translate, rotate, scale, perspective, and opacity should not fight one another.

## HyperFrames
Use existing shot kinds and the project theme before adding custom HTML/CSS. Keep generated output deterministic and avoid remote scripts, fonts, and assets. Ensure the HTML references vendored/local dependencies.

## Typography and transitions
Use brand type roles: title for expressive headlines, body for readable supporting text, mono for technical labels/data. Maintain contrast and mobile readability. Transitions should be motivated by subject movement, shape, sound, or narrative change—not used as decoration.

## Performance and QA
Avoid expensive filters over full-frame layers unless tested. Check text overflow, aliasing, clipping, overlapping safe areas, dropped frames, and visual jitter. Provide reusable components and usage examples when adding a new primitive.
