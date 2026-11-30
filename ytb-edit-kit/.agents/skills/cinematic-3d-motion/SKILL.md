---
name: cinematic-3d-motion
description: Build purposeful 3D scenes, spatial motion graphics, camera choreography, and layered animation using the project's existing Three.js, React Three Fiber, Drei, GSAP, Theatre.js, and postprocessing dependencies.
---

# Cinematic 3D and Motion

Use this skill when a scene benefits from real spatial depth, dimensional objects, camera movement, or choreographed motion. Read the director and cinematography skills first.

## Existing toolchain

The repository already declares Three.js, React Three Fiber, Drei, GSAP, Theatre.js, Rive, and postprocessing alongside Remotion. Treat package.json and package-lock.json as the authority. Verify actual installed versions and peer compatibility before relying on an API. Do not add a second animation framework or upgrade dependencies as a first step.

- **Three.js / R3F / Drei:** geometry, materials, lighting, camera, 3D assets, spatial scenes.
- **GSAP:** deterministic multi-element choreography and timeline sequencing.
- **Theatre.js:** authoring/keyframing where its existing integration is appropriate.
- **Rive:** vector/UI state animation when the project already uses it.
- **Postprocessing:** restrained finishing effects, not a substitute for lighting or composition.
- **Remotion:** deterministic frame-based rendering and composition orchestration.

## Build principles

1. Start from a story beat and a storyboard frame, not from a cool effect.
2. Define object scale, coordinate system, camera, lighting, and composition before adding detail.
3. Keep scene components modular: environment, subject, secondary objects, lighting, camera rig, overlays, and animation timeline.
4. Make animation deterministic and seekable by frame/time. Avoid unseeded randomness, wall-clock timing, network fetches, and state that depends on render order.
5. Use explicit units and named constants for dimensions, timing, camera targets, and animation states.
6. Keep expensive geometry, textures, shadows, and postprocessing proportional to the final output resolution and frame rate.
7. Use instancing, compressed/local textures, sensible segment counts, and cached resources when repeated geometry is needed.
8. Provide a graceful fallback or simpler 2D treatment if a 3D asset, shader, or effect fails.
9. Ensure text remains crisp and readable; do not force long text into 3D perspective.
10. Clean up resources and avoid leaking GPU resources across renders.

## Motion design

- Animate with a clear anticipation → action → settle pattern when appropriate.
- Establish a hierarchy: primary subject first, supporting elements second, ambient motion last.
- Use consistent easing families and meaningful offsets. Stagger only when it clarifies sequence or causality.
- Avoid perpetual idle motion, random floating objects, gratuitous camera shake, and excessive overshoot.
- Use motion contrast: a still frame before a major reveal can increase impact.
- Respect narration timing and audio transients; don't make every movement hit every beat.

## Remotion-specific constraints

Use frame-based values derived from the composition's frame rate and current frame. Keep all animations deterministic across render workers. Avoid browser-only APIs during render. Preload local media and fonts. Test representative frames and the complete render. Do not assume an effect that works in browser preview will render identically in headless Chromium.

## HyperFrames-specific constraints

HyperFrames currently uses HTML/CSS shot compositions and a Python build pipeline. Use the existing shot kinds and shared theme before creating new kinds. Check `KINDS.md`, `theme.py`, `kinds.py`, and the existing project's `shots.py`. Avoid replacing the renderer to introduce 3D. If the current pipeline cannot support a scene, document the smallest isolated extension or create the scene as a separate tested asset/video layer.

## Performance and render safety

- Profile the expensive scene before optimizing blindly.
- Avoid excessive transparent overdraw, huge textures, high sample counts, deep shadow maps, and unnecessary full-screen effects.
- Render a low-resolution/short-range test first.
- Record frame rate, dimensions, duration, renderer, and any quality settings.
- Inspect both motion and still frames for z-fighting, aliasing, banding, clipping, flicker, and temporal instability.
