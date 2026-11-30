# Cinematic shot-design standard

## Shot card template

Use this schema in planning documents or JSON shot plans. Add fields only when they are useful.

```yaml
id: S010
purpose: Reveal the scale of the problem
narration:
  text: "Exact approved script line."
  start_seconds: 12.4
  end_seconds: 16.8
format:
  width: 1920
  height: 1080
  fps: 30
visual:
  subject: "One clear subject"
  action: "One readable visual event"
  composition: "Subject on right third; negative space left"
  layers:
    foreground: "Soft out-of-focus practical detail"
    midground: "Hero subject"
    background: "Environment / depth cue"
camera:
  shot_size: medium
  lens_look: "35mm natural perspective"
  movement: "slow push-in"
  movement_start_frame: 0
  movement_end_frame: 132
  easing: "ease-in-out"
lighting:
  key: "soft motivated key"
  fill: "restrained"
  rim: "subtle separation"
motion:
  beats:
    - frame: 0
      event: "Hold and establish"
    - frame: 30
      event: "Subject movement begins"
transition:
  in: "match cut"
  out: "cut on action"
sound:
  ambience: "low room tone"
  sfx: "subtle mechanical movement"
  music: "hold tension, no competing melody"
assets:
  - path: "public/example.mp4"
    provenance: "project footage"
engine: remotion
continuity:
  previous_shot_link: "same light direction and screen geography"
  next_shot_link: "match movement direction"
```

## Composition rules
- One primary subject and one primary action per shot.
- Establish a clear focal hierarchy: hero, support, atmosphere.
- Use foreground/midground/background only when depth helps tell the story.
- Preserve readable negative space for titles and captions.
- Respect platform-safe areas, subtitle zones, and UI overlays.
- Build shots for the final aspect ratio, not by blindly cropping a landscape master.
- Use scale changes, angle changes, movement, and graphic contrast to create rhythm; do not rely on constant zoom.
- Keep camera movement motivated by attention, discovery, scale, or emotional emphasis.
- Give each shot a beginning, a visual event, and a clean exit.
- Use transitions to connect meaning, direction, shape, motion, or sound—not to show off a transition pack.

## Motion principles
- Animate anticipation, action, and settle when the action benefits from them.
- Choose easing according to physical intent. Heavy objects accelerate and settle differently from UI elements.
- Stagger related elements with a clear hierarchy; avoid every element moving at once.
- Use motion blur, depth of field, particles, chromatic effects, and shake sparingly and intentionally.
- Avoid fake handheld motion on every shot.
- Keep critical text stable long enough to read.
- Avoid sub-frame timing assumptions; convert events to explicit frame boundaries.

## 3D scene rules
- Define world scale and camera before modeling details.
- Use motivated key/fill/rim lighting and physically plausible material response unless the art direction explicitly calls for stylization.
- Use real depth, silhouette, and occlusion; do not substitute a flat HUD for an explanatory 3D model.
- Control polygon count, texture resolution, shadow cost, and postprocessing for render budget.
- Ensure 3D text and labels remain legible at final delivery size.
- Provide a static or lower-cost fallback for expensive scenes when practical.
