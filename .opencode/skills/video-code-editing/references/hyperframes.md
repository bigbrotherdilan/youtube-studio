# HyperFrames reference

HyperFrames (HeyGen, Apache 2.0): write HTML, render video. Requires Node 22+ and FFmpeg.

## Install the official skills first (if the environment allows)
```bash
npx hyperframes skills update          # core skills matching your CLI version
# or
npx skills add heygen-com/hyperframes
# Claude Code plugin
claude plugin marketplace add heygen-com/hyperframes
claude plugin install hyperframes@hyperframes
```
Official skills: `/hyperframes` (authoring contract - read first), `/hyperframes-cli`, `/hyperframes-registry` (~450 ready blocks), `/media-use` (music, SFX, voiceover, transcripts, cutouts), plus on-demand `/figma`, `/slideshow`, `/remotion-to-hyperframes`. If they are installed, defer to them where they conflict with this file; they track the current release.

## CLI
```bash
npx hyperframes init my-video     # scaffold
cd my-video
npx hyperframes lint              # validate composition (check CLI help for exact subcommands)
npx hyperframes preview           # browser preview, live reload
npx hyperframes render            # MP4 output
npx hyperframes add data-chart    # install a catalog block as editable source
npx hyperframes add flash-through-white
npx hyperframes share             # review link (needs auth login)
```
CLI flags change between releases: run `npx hyperframes --help` / `<cmd> --help` rather than guessing.

## Composition anatomy
```html
<div id="stage" data-composition-id="launch" data-start="0" data-width="1920" data-height="1080">
  <video class="clip" data-start="0" data-duration="6" data-track-index="0" src="intro.mp4" muted playsinline></video>
  <h1 id="title" class="clip" data-start="1" data-duration="4" data-track-index="1">Launch day</h1>
  <audio data-start="0" data-duration="6" data-track-index="2" data-volume="0.5" src="music.wav"></audio>

  <script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script>
  <script>
    const tl = gsap.timeline({ paused: true });          // MUST be paused
    tl.from("#title", { opacity: 0, y: 40, duration: 0.8 }, 1);   // position arg = seconds
    window.__timelines = window.__timelines || {};
    window.__timelines.launch = tl;                       // key = data-composition-id
  </script>
</div>
```
- Times are **seconds**. `data-track-index` = layer (higher is on top for visual; separate indexes for overlapping audio).
- Animation must be seekable: a paused GSAP timeline registered on `window.__timelines`, or another supported adapter (CSS, Lottie, Three.js, Anime.js, WAAPI). No `setTimeout`/`setInterval`/wall-clock logic.
- Keep the GSAP tween start times aligned with each element's `data-start` so entrances happen when the clip appears.
- Fonts: load via `@font-face` from a local file or a Google Fonts link and wait for it; a fallback font changes layout in the render.
- Sub-compositions/scenes: split long videos into scene files or sections each with their own timeline offset instead of one huge script.

## Patterns for editing

**Talking head + captions**
1. Main `<video>` on track 0, full length, volume 1.
2. Transcribe (see editing-recipes.md) -> JSON of words with start/end.
3. Generate a caption block in a script (not by hand): one `<div class="cap">` per 2-4 word group with `data-start`/`data-duration` from the word timings; GSAP `from` pop-in per group; highlight the active word with a tween on colour/scale at that word's start time.

**Cutting silence / filler**: do it in FFmpeg first, or build the video as several `<video>` clips on the same track using `data-start` for timeline position and a media-start offset attribute if the CLI docs list one (check `/hyperframes` skill / docs: the exact attribute for in-point trimming can differ by version). Safest fallback: pre-cut with FFmpeg and re-transcribe the cut file so caption times match.

**Overlays / lower thirds / charts / maps**: check the catalog first (`npx hyperframes add <block>`) before hand-building. Edit the installed source to match brand.

**Transitions**: shader transitions (`@hyperframes/shader-transitions`, e.g. `flash-through-white`) between scenes; otherwise opacity/clip-path/scale tweens with 0.3-0.6s overlap.

**Vertical video**: set `data-width="1080" data-height="1920"`, and design for the central safe zone (keep UI/platform chrome clear at top ~120px and bottom ~250px).

## Debugging
- Blank frame / nothing animates -> timeline not paused or not registered under the exact composition id.
- Element visible too early/late -> `data-start`/`data-duration` mismatch with the tween times.
- Audio missing -> `muted` on the `<video>` is intentional; add separate `<audio>` or ensure the track's audio is supported by the version in use; check with `ffprobe` on the output.
- Output differs from preview -> something non-deterministic (random, wall-clock, lazy-loaded asset). Remove it.
