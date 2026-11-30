# Premium look: design system + production spec

"Premium" = restraint, consistency, clear hierarchy, clean sound. Fewer elements, better done.

## Design tokens (put in one file and reuse everywhere)
```json
{
  "canvas": {"width": 3840, "height": 2160, "fps": 30, "safeMargin": 0.06},
  "color": {"bg": "#0B0D12", "surface": "#141821", "text": "#F5F7FA", "muted": "#9AA4B2", "accent": "#4F8CFF", "positive": "#34D399", "negative": "#F87171"},
  "type": {"display": "Inter Tight 700", "body": "Inter 500", "mono": "JetBrains Mono 500", "scale": [28, 40, 56, 80, 120], "lineHeight": 1.15, "tracking": "-0.01em"},
  "motion": {"enter": 0.5, "exit": 0.3, "ease": "power3.out", "stagger": 0.06},
  "space": [8, 16, 24, 40, 64, 96]
}
```
Use 1-2 typefaces, one accent colour, an 8-pt spacing grid, text kept inside the safe margin. Load fonts explicitly (a fallback silently ruins layout). Build at 1080p for speed and 4K for final upload when possible: YouTube serves higher bitrate for 4K uploads, which looks cleaner even on 1080 screens.

## Visual rules
- **Hierarchy**: one focal element per frame; titles 80+ px at 1080p equivalent; secondary text muted.
- **Backgrounds**: dark neutral or soft gradient with subtle texture/grain (<=3% opacity), not busy stock loops.
- **Lower thirds, chapter cards, charts**: rounded corners (12-24 px), soft shadows, consistent padding, identical animation for the same element type.
- **Data graphics**: animate lines/bars in 0.6-1.0 s with ease-out, label directly (no legends), highlight the number that matters, always show source.
- **Screen recordings**: frame in a device/window chrome with rounded corners and shadow, zoom into the action, blur or mask irrelevant info and any private data.
- **Colour grade footage**: neutral balance, gentle contrast curve, controlled highlights, consistent skin tones across shots; apply one LUT/grade to the whole video.
- **Camera**: stable framing, eyes on the upper third, shallow depth if available, clean background with intentional practical lights.
- **B-roll**: licensed, relevant, 1.5-4 s, slow push-in 100->108%; never filler.
- **Captions**: 2-4 words, bold sans, high contrast, accent on the key word, inside safe area; make them optional style, not wallpaper.

## Motion rules
- Ease-out in, ease-in out; never linear except progress bars. 0.3-0.6 s for UI moves; spring only for deliberate pops.
- Same entrance for same element type; stagger lists by 0.05-0.08 s; maximum two movements simultaneously.
- Transitions: straight cuts and quick dissolves most of the time; one signature transition for chapter changes. Avoid gimmicky wipes.
- Add a visual change every 4-8 s (long-form) but keep each one purposeful.

## Sound (half of "premium")
- Voice: dynamic or good condenser mic, treated room, high-pass at ~80 Hz, light de-ess and compression, normalise to about -16 LUFS integrated for the voice mix, final master near -14 LUFS with true peak <= -1 dBTP.
- Music: licensed or original, low-key, ducked 12-18 dB under speech; fade in/out 0.5-1 s; swap tracks at chapter breaks.
- SFX: subtle whooshes on transitions, soft UI ticks on data reveals, room tone under cuts. Never compete with the voice.
- Remove clicks, plosives, long breaths; keep small natural pauses before reveals.

## Build notes for the code tools
- **HyperFrames**: store tokens as CSS variables on the stage; reuse catalog blocks (`npx hyperframes add data-chart`, transitions, overlays) and restyle them to the tokens; one paused GSAP timeline per scene; keep `data-start`/`data-duration` aligned with tween times.
- **Remotion**: a `theme.ts` exporting the tokens; shared `<Title>`, `<LowerThird>`, `<Chart>` components; fonts via `@remotion/google-fonts`; `<OffthreadVideo>` for footage; `<TransitionSeries>` for scene changes.
- Both: deterministic only (no wall-clock or unseeded randomness); render stills for QA before the full render.

## Export checklist
- H.264 (or ProRes master) at high bitrate, constant frame rate matching source, 4K if the pipeline allows, AAC 320 kbps or lossless audio, `-movflags +faststart`.
- Check on a phone speaker and headphones, and on a bright phone screen (text readable, contrast fine).
- Thumbnail made at 1280x720 minimum, under 2 MB, matching the same design tokens so the channel reads as one brand.
- Final QA: first frame, last frame, every graphic, every chapter transition, captions spelling, proper nouns, numbers vs sources.
