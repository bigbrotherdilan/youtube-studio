# Motion system

Use the shared Remotion primitives in `src/CinematicMotion.jsx` for frame-driven camera moves, depth atmosphere, and reveal wipes. Keep them deterministic: derive all values from Remotion's current frame and explicit composition FPS/duration.

Motion vocabulary:
- **Push / pull:** scale change that guides attention or reveals scale.
- **Drift:** restrained lateral/vertical camera movement.
- **Orbit:** subtle perspective change for dimensional subjects; avoid on flat UI.
- **Depth:** motivated foreground/background separation, atmospheric falloff, and parallax only when layers plausibly occupy different planes.
- **Reveal:** wipe/mask/occlusion tied to the subject or story beat.

Do not add a new animation dependency. GSAP is already present for HyperFrames; Remotion should use frame-derived interpolation/spring values unless a concrete authoring need justifies a separate integration. Preview representative frames and check for edge exposure, clipping, and jitter.
