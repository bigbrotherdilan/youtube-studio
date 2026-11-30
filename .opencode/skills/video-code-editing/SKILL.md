---
name: video-code-editing
description: Edit and produce videos with code using Remotion (React) or HyperFrames (HTML + GSAP) - talking-head edits, jump-cut trimming, animated captions, motion graphics, lower thirds, product launch videos, explainers, b-roll overlays, music and sound mixing, and rendering to MP4. Use this skill whenever the user mentions Remotion, HyperFrames or Hyperframes, programmatic video, "edit a video with Claude Code", animated subtitles or captions, motion graphics from code, turning a script or website into a video, or wants an edit "like this video" - even if they do not name a tool. Also use it for porting a Remotion composition to HyperFrames.
---

# Video code editing (Remotion + HyperFrames)

Both tools render video the same way: a headless Chrome seeks to each frame, takes a screenshot, and FFmpeg encodes the frames (plus audio) into an MP4. You describe the video as code, so every edit is a diff and every render is repeatable.

| | HyperFrames | Remotion |
|---|---|---|
| Author | HTML + CSS + GSAP, `data-*` attributes for timing | React components (TSX) |
| Build step | none, `index.html` plays as-is | bundler |
| Licence | Apache 2.0 | source-available, paid above small-team limits |
| Best for | agent-driven edits, fast iteration, ready-made catalog blocks | React teams, data-driven templates, mature cloud rendering (Lambda) |

## Step 0: pick the tool

1. User named one -> use it.
2. Existing project -> check for `remotion.config.ts` / `src/Root.tsx` (Remotion) or `index.html` with `data-composition-id` (HyperFrames). Stay in that tool.
3. Otherwise default to **HyperFrames** (no build step, plain HTML, easiest for an agent to iterate). Choose **Remotion** if the user already has React, wants per-render props/data templating at scale, or needs a licence-agnostic ecosystem of React libraries.
4. Say which one you chose and why in one sentence.

Then read the matching reference before writing code:
- HyperFrames -> `references/hyperframes.md`
- Remotion -> `references/remotion.md`
- Raw footage work (cutting silence, captions, audio, b-roll) in either tool -> `references/editing-recipes.md`

## Step 1: capture the brief

Before building, pin down (ask only what you cannot infer, max one or two questions):
- **Source**: raw footage? script only? a website/URL? screen recording?
- **Format**: 16:9 (1920x1080), 9:16 (1080x1920) for Shorts/Reels/TikTok, or 1:1.
- **Length** and **fps** (30 default, 60 for screen recordings with fast motion).
- **Style**: reference video, brand colors, fonts, logo. If the user shares a reference video you cannot watch, ask them to describe the pacing, caption style and graphics, or to paste a few screenshots.
- **Audio**: keep original voice? music? sound effects?

Write a short **shot plan**: a table of `time range | what is on screen | animation | audio`. Show it only if the video is longer than ~20 seconds or the user is unsure; otherwise just build.

## Step 2: the work loop

1. **Scaffold**: `npx hyperframes init my-video` or `npx create-video@latest`.
2. **Prepare media**: probe with `ffprobe`, normalise formats, transcribe, detect silences (see recipes).
3. **Build the timeline** in layers: footage -> b-roll/overlays -> graphics -> captions -> audio.
4. **Check cheaply**: lint, then render single still frames at key moments (title in, mid-transition, last frame) and look at them. Do not render the full video to find a typo.
5. **Preview** in the browser/Studio for timing feel.
6. **Render**: final MP4 only once stills look right.
7. **Deliver**: put the MP4 (and project source) in `/mnt/user-data/outputs/`, present it, and summarise what the edit does in two or three lines.

## Style defaults for "edited like a creator video"

Apply unless the user or reference says otherwise:
- **Pacing**: cut dead air and filler; a visual change (cut, zoom, graphic, caption emphasis) every 2-4 seconds.
- **Captions**: 2-4 words at a time, large, bold sans-serif, safe-area aware, active word highlighted, lower-middle of frame for vertical video.
- **Motion**: ease-out on entrances (`power3.out` / Remotion `Easing.out(Easing.cubic)`), ease-in on exits, 8-12 frames for UI-style moves, springs for pops. Never linear except progress bars.
- **Hierarchy**: one idea per screen; titles 80px+ on 1080p; keep text inside a 90% safe area.
- **Punch-ins**: subtle 105-115% scale on emphasis words; alternate between two crop levels on talking-head to hide jump cuts.
- **Audio**: voice first. Music at roughly -22 to -18 dB under speech, duck further while talking, fade in/out 0.5-1s. Add short whooshes/clicks on graphic entrances only if they feel natural.
- **Colour/type**: max two fonts, one accent colour; load fonts explicitly (a missing font silently falls back and changes layout).

## Rules that prevent most failures

- **Everything must be a pure function of time.** No `setTimeout`, no CSS animations driven by wall-clock, no `Math.random()` without a seed, no network fetches during render. Use frame/time-seekable animation only.
- **Use `<OffthreadVideo>` (Remotion) / muted `<video>` with `data-start` (HyperFrames)** for footage, and keep source video encoded as H.264 with a fixed frame rate; convert variable-frame-rate phone footage first (`ffmpeg -i in.mp4 -r 30 -c:v libx264 -crf 18 -c:a aac out.mp4`).
- **Local files only.** Put assets in `public/` (Remotion) or next to `index.html` (HyperFrames) and reference them by relative path.
- **Check dimensions and duration** in the config match the footage, otherwise you get black bars or truncated video.
- **Do not trust, verify**: after rendering run `ffprobe` for duration/resolution and extract a frame (`ffmpeg -ss 3 -i out.mp4 -frames:v 1 check.png`) and view it.
- Needs Node 22+ and FFmpeg. If `npx` or the network is unavailable in the current environment, say so, write the project so the user can run it locally, and give the exact commands.

## Porting Remotion -> HyperFrames

Map concepts, then verify frame by frame: `<Composition>` -> root `data-composition-id` element; `<Sequence from durationInFrames>` -> `data-start` / `data-duration` (seconds); `interpolate()` / `spring()` -> GSAP tweens on a paused timeline registered at `window.__timelines[id]`; `<OffthreadVideo>` / `<Audio>` -> `<video>` / `<audio>` with data attributes; props -> inline JSON or template variables. HyperFrames also ships a `/remotion-to-hyperframes` skill (`npx hyperframes skills update remotion-to-hyperframes`) - prefer it when available.
