---
name: three-dimensional-animation
description: Design and implement real-time 3D scenes, product reveals, spatial interfaces, camera rigs, lighting, materials, and animation using Three.js, React Three Fiber, and Drei.
---

# Three-Dimensional Animation

Use true 3D when geometry, spatial camera movement, lighting, material response, or object interaction materially improves the story. Do not use 3D merely because the project has a 3D library.

## Scene brief
Specify subject geometry, scale, origin, materials, environment, camera, focal length/look, lighting, shadows, animation beats, render budget, and output aspect ratio. Establish a clear silhouette and focal point.

## Stack
Prefer the existing Three.js, @react-three/fiber, and @react-three/drei dependencies. Reuse installed versions; do not upgrade packages or add render dependencies without auditing package.json, lockfile, compatibility, and local hardware constraints.

## Implementation
- Keep scene components modular: scene, camera rig, lighting, materials, animation, overlays.
- For Remotion, derive scene state from useCurrentFrame and explicit FPS. Use deterministic frame seeking; do not depend on real-time requestAnimationFrame progress.
- Use useThree only for renderer/scene/camera integration, not as a substitute for deterministic time.
- Control pixel ratio, geometry complexity, texture size, shadow maps, postprocessing, and sample counts.
- Prefer baked lighting, instancing, and optimized geometry when appropriate.
- Keep text and UI crisp as 2D overlays unless perspective is essential.
- Avoid unbounded particle systems and excessive transparent overdraw.

## Export
Validate WebGL compatibility in the target rendering environment. Test frame seeking, GPU memory, render duration, antialiasing, alpha handling, and output color. Provide a non-WebGL or reduced-quality fallback where practical.
