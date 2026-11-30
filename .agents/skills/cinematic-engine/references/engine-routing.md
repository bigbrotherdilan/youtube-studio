# Engine routing and integration contract

The project deliberately supports two engines. Do not force every video through one engine.

## Choose Remotion when
- the composition is React/component-centric;
- the edit benefits from frame-driven React state and reusable visual components;
- the target is a vertical short or a structured composition already living under `src/`;
- React Three Fiber / Drei scenes need to live inside the Remotion composition;
- deterministic composition, parameterized variants, and reusable React layouts are priorities.

Known project entry points include `src/Root.jsx`, `src/index.js`, and `src/VelocityShort.jsx`. Confirm the current composition registry and scripts before changing them.

## Choose HyperFrames when
- the work is built around the existing shot-plan / HTML composition pipeline;
- the edit uses `ytb-edit-kit/tools/edit_kit/` and its shot kinds;
- narration word timings, shot timing JSON, and multi-part scene assembly drive the edit;
- a documentary or explainer is already structured in `ytb-edit-kit/videos/<project>/`.

Known tools include `new_video.py`, `build.py`, `storyboard.py`, `kinds.py`, `theme.py`, and `final_check.py`. Read their current interfaces before invocation; do not infer CLI flags.

## Use a hybrid only when there is a clear benefit
Examples:
- Render a complex 3D/React scene in Remotion, then use it as a bounded clip in a HyperFrames documentary.
- Build a HyperFrames documentary sequence, then reuse selected shots in a Remotion short.
- Render transparent overlays or image sequences from one engine for compositing in the other.

Hybrid contract:
1. Define one master frame rate and exact frame counts.
2. Define resolution, aspect ratio, color space, alpha behavior, and audio sample rate.
3. Specify whether interchange is ProRes/alpha, PNG sequence, WebM alpha, or another actually supported format.
4. Use explicit filenames and deterministic start/end frames.
5. Avoid re-encoding intermediate files repeatedly.
6. Keep final audio mix and final mux ownership unambiguous.
7. Verify the interchange codec and alpha support on the target machine before building a large sequence.

## Engine decision table

| Situation | Default |
|---|---|
| Existing `VelocityShort.jsx` vertical short | Remotion |
| Existing HyperFrames documentary project | HyperFrames |
| New complex R3F hero shot | Remotion scene, then export/interchange if useful |
| Word-timed long-form edit with shot plan | HyperFrames |
| Simple title card / diagram already covered by HyperFrames shot kinds | HyperFrames |
| Reusable animated React UI / data visualization | Remotion |
| Both engines add meaningful value | Hybrid, with explicit interchange |

## Dependency policy

The package manifest already declares the core families Remotion, React, HyperFrames, Three.js, React Three Fiber, Drei, GSAP, Theatre.js, Rive, and postprocessing. Treat those declarations as a starting point, not proof that every package is installed or mutually compatible.

Before adding or upgrading anything:
- inspect `package.json` and `package-lock.json`;
- check the installed package version and peer dependencies;
- identify whether an existing library already solves the problem;
- make one isolated change and run the relevant build/render smoke test;
- do not update the entire dependency tree as part of a visual task.

## Current integration risks to verify
- Remotion's current typography/colors should be reconciled with `ytb-edit-kit/brand/design.json` only through a deliberate shared-token plan; do not silently restyle existing videos.
- HyperFrames' documented shot layouts are primarily 16:9. Check every layout for 9:16 safe areas before using it in a short.
- Font download at render time can make offline builds nondeterministic. Prefer pinned local font assets/cache and verify licensing.
- Keep engine-specific timing models isolated; do not make one engine depend on the other's runtime.
