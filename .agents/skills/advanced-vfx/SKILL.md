---
name: advanced-vfx
description: Plan and implement advanced visual effects, compositing, shaders, particles, tracking, procedural visuals, and post-processing for cinematic video.
---

# Advanced VFX

Effects must clarify, reveal, connect, or intensify the subject. Start with the clean plate and the intended composite—not an effect preset.

## Effect brief
Document source layers, alpha/transparency, masks, depth order, tracking or camera assumptions, color space, timing, blend mode, motion, and fallback.

## Techniques
Choose the least expensive technique that achieves the result:
- 2D compositing and masks for graphic reveals.
- Shader effects for controlled distortion, displacement, light, or material response.
- Particles for a motivated physical or informational phenomenon.
- Tracking and projection only when the source supports stable tracking.
- Postprocessing for restrained finishing, not as a substitute for lighting and art direction.

## Technical discipline
Check premultiplied alpha, edge halos, color-space conversion, banding, aliasing, motion blur, temporal stability, z-fighting, and transparent overdraw. Keep effects deterministic and frame-addressable. Seed procedural randomness.

Avoid default glitch, scanlines, HUD clutter, chromatic aberration, random sparks, and unmotivated lens flares. Preserve source footage and render intermediate passes to new output paths. Document GPU/performance costs and provide a reduced-cost fallback.
